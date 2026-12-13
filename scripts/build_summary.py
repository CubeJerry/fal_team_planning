#!/usr/bin/env python3
"""Generate per-season AI-readable summaries, longitudinal daily CSVs, and master data/index.json.

For each target season under data/<season_slug>/, reads append-only history.csv and writes:
  - data/<season_slug>/daily_growth.csv    (longitudinal daily time-series with DoD & cumulative deltas)
  - data/<season_slug>/latest_summary.md   (compact AI-readable report)
  - data/<season_slug>/latest_summary.json (structured JSON with full snapshot timeline & multi-horizon growth)
And regenerates:
  - data/index.json                        (master cross-season database catalog)
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from season_config import (  # noqa: E402
    CONFIG_PATH,
    DATA_ROOT,
    SeasonConfig,
    get_enabled_seasons,
    parse_utc,
    resolve_season_config,
    season_sort_key,
)

RAW_REPO_BASE = "https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main"

# Rolling growth windows: (key, label, target_hours, min_hours, max_hours)
GROWTH_WINDOWS = [
    ("24h", "24-Hour Growth", 24.0, 12.0, 42.0),
    ("3d", "3-Day Growth", 72.0, 48.0, 108.0),
    ("7d", "7-Day Growth", 168.0, 120.0, 228.0),
    ("14d", "14-Day Growth", 336.0, 264.0, 408.0),
]

MIN_BASE_PTW_FOR_PCT = 500
MIN_BASE_FAVS_FOR_PCT = 20
TOP_GROWTH_ROWS = 15
TOP_UNKNOWN_EPISODES_ROWS = 30
PREMIERE_BUCKETS = ["Week 1", "Week 2", "Week 3+", "TBA"]

DAILY_GROWTH_COLUMNS = [
    "date_utc",
    "snapshot_timestamp_utc",
    "mal_id",
    "title",
    "type",
    "fal_eligible",
    "is_sequel",
    "episodes",
    "aired_from",
    "fal_premiere_week",
    "plan_to_watch",
    "favorites",
    "fav_to_ptw_ratio",
    "members",
    "watching",
    "completed",
    "on_hold",
    "dropped",
    "score",
    "scored_by",
    "ptw_delta_prev_day",
    "ptw_pct_prev_day",
    "fav_delta_prev_day",
    "fav_pct_prev_day",
    "ptw_delta_since_first",
    "ptw_pct_since_first",
    "fav_delta_since_first",
    "fav_pct_since_first",
    "days_since_first_seen",
]


def parse_iso_utc(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(timezone.utc)


def parse_int(val: Any) -> int | None:
    if val is None:
        return None
    s = str(val).strip()
    if s == "":
        return None
    try:
        return int(float(s))
    except ValueError:
        return None


def parse_float(val: Any) -> float | None:
    if val is None:
        return None
    s = str(val).strip()
    if s == "":
        return None
    try:
        return float(s)
    except ValueError:
        return None


def parse_bool(val: Any) -> bool:
    return str(val).strip().lower() in {"true", "1", "yes"}


def load_shows_catalog(shows_path: Path | None) -> dict[int, dict[str, str]]:
    """Load static/latest show metadata keyed by mal_id from shows.csv if present."""
    catalog: dict[int, dict[str, str]] = {}
    if shows_path is None or not shows_path.exists():
        return catalog
    with shows_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for raw in reader:
            mid = parse_int(raw.get("mal_id"))
            if mid is not None:
                catalog[mid] = dict(raw)
    return catalog


def normalize_row(raw: dict[str, str], show_meta: dict[str, str] | None = None) -> dict[str, Any]:
    meta = show_meta or {}
    ptw = parse_int(raw.get("plan_to_watch"))
    favs = parse_int(raw.get("favorites"))
    ratio = parse_float(raw.get("fav_to_ptw_ratio"))
    if ratio is None and ptw and ptw > 0 and favs is not None:
        ratio = round(favs / ptw, 6)

    def _pick(field: str, fallback: str = "") -> str:
        val = raw.get(field)
        if val is not None and str(val).strip() != "":
            return str(val).strip()
        mval = meta.get(field)
        if mval is not None and str(mval).strip() != "":
            return str(mval).strip()
        return fallback

    return {
        "timestamp_utc": (raw.get("timestamp_utc") or "").strip(),
        "mal_id": parse_int(raw.get("mal_id")),
        "title": _pick("title"),
        "title_english": _pick("title_english"),
        "mal_url": _pick("mal_url"),
        "type": _pick("type"),
        "source": _pick("source"),
        "studios": _pick("studios"),
        "duration": _pick("duration"),
        "is_sequel": parse_bool(_pick("is_sequel", "False")),
        "episodes": parse_int(raw.get("episodes")),
        "aired_from": (raw.get("aired_from") or "").strip(),
        "fal_premiere_week": (raw.get("fal_premiere_week") or "TBA").strip() or "TBA",
        "fal_eligible": parse_bool(meta.get("fal_eligible") if meta.get("fal_eligible") not in (None, "") else raw.get("fal_eligible", "False")),
        "eligibility_note": (str(meta.get("eligibility_note")).strip() if meta.get("eligibility_note") not in (None, "") else _pick("eligibility_note")),
        "members": parse_int(raw.get("members")),
        "plan_to_watch": ptw,
        "watching": parse_int(raw.get("watching")),
        "completed": parse_int(raw.get("completed")),
        "on_hold": parse_int(raw.get("on_hold")),
        "dropped": parse_int(raw.get("dropped")),
        "favorites": favs,
        "fav_to_ptw_ratio": ratio,
        "score": parse_float(raw.get("score")),
        "scored_by": parse_int(raw.get("scored_by")),
    }


def load_snapshots(
    csv_path: Path,
    shows_path: Path | None = None,
) -> list[tuple[str, datetime, dict[int, dict[str, Any]]]]:
    """Load append-only history.csv joined with shows.csv into chronological snapshots."""
    if not csv_path.exists():
        raise FileNotFoundError(f"History CSV not found: {csv_path}")

    resolved_shows_path = shows_path if shows_path is not None else (csv_path.parent / "shows.csv")
    catalog = load_shows_catalog(resolved_shows_path)

    by_ts: dict[str, dict[int, dict[str, Any]]] = defaultdict(dict)
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for raw in reader:
            mal_id = parse_int(raw.get("mal_id"))
            if mal_id is None:
                continue
            row = normalize_row(raw, catalog.get(mal_id))
            ts = row["timestamp_utc"]
            if not ts:
                continue
            by_ts[ts][mal_id] = row

    snapshots = [(ts, parse_iso_utc(ts), rows) for ts, rows in by_ts.items()]
    snapshots.sort(key=lambda item: item[1])
    return snapshots


def sort_key_popularity(row: dict[str, Any]) -> tuple[int, int, int]:
    ptw = row["plan_to_watch"] if row["plan_to_watch"] is not None else -1
    members = row["members"] if row["members"] is not None else -1
    favs = row["favorites"] if row["favorites"] is not None else -1
    return (ptw, members, favs)


def find_snapshot_for_window(
    snapshots: list[tuple[str, datetime, dict[int, dict[str, Any]]]],
    latest_dt: datetime,
    target_hours: float,
    min_hours: float,
    max_hours: float,
) -> tuple[str, datetime, dict[int, dict[str, Any]], float] | None:
    """Find historical snapshot closest to target_hours within [min_hours, max_hours]."""
    best: tuple[float, tuple[str, datetime, dict[int, dict[str, Any]], float]] | None = None
    for ts, dt, rows in snapshots[:-1]:
        age_hours = (latest_dt - dt).total_seconds() / 3600.0
        if min_hours <= age_hours <= max_hours:
            distance = abs(age_hours - target_hours)
            candidate = (ts, dt, rows, age_hours)
            if best is None or distance < best[0]:
                best = (distance, candidate)
    return best[1] if best else None


def compute_growth_for_snapshot(
    latest_rows: dict[int, dict[str, Any]],
    prev_rows: dict[int, dict[str, Any]],
    elapsed_hours: float,
    baseline_ts: str,
    window_label: str,
) -> dict[str, Any]:
    """Compute top absolute and percentage risers for PTW and Favorites (eligible shows)."""
    ptw_deltas: list[dict[str, Any]] = []
    fav_deltas: list[dict[str, Any]] = []

    for mal_id, cur in latest_rows.items():
        if not cur["fal_eligible"]:
            continue
        prev = prev_rows.get(mal_id)
        if not prev:
            continue

        cur_ptw = cur["plan_to_watch"]
        prev_ptw = prev["plan_to_watch"]
        if cur_ptw is not None and prev_ptw is not None:
            abs_diff = cur_ptw - prev_ptw
            pct_diff = (abs_diff / prev_ptw * 100.0) if prev_ptw > 0 else None
            weekly_rate = (abs_diff / elapsed_hours * 168.0) if elapsed_hours > 0 else None
            ptw_deltas.append(
                {
                    "mal_id": mal_id,
                    "title": cur["title"],
                    "mal_url": cur["mal_url"],
                    "prev_ptw": prev_ptw,
                    "curr_ptw": cur_ptw,
                    "delta_abs": abs_diff,
                    "delta_pct": round(pct_diff, 2) if pct_diff is not None else None,
                    "est_weekly_ptw": round(weekly_rate) if weekly_rate is not None else None,
                    "is_sequel": cur["is_sequel"],
                    "fal_premiere_week": cur["fal_premiere_week"],
                }
            )

        cur_fav = cur["favorites"]
        prev_fav = prev["favorites"]
        if cur_fav is not None and prev_fav is not None:
            abs_diff = cur_fav - prev_fav
            pct_diff = (abs_diff / prev_fav * 100.0) if prev_fav > 0 else None
            fav_deltas.append(
                {
                    "mal_id": mal_id,
                    "title": cur["title"],
                    "mal_url": cur["mal_url"],
                    "prev_favorites": prev_fav,
                    "curr_favorites": cur_fav,
                    "delta_abs": abs_diff,
                    "delta_pct": round(pct_diff, 2) if pct_diff is not None else None,
                    "curr_ptw": cur_ptw,
                    "is_sequel": cur["is_sequel"],
                    "fal_premiere_week": cur["fal_premiere_week"],
                }
            )

    ptw_top_abs = sorted(ptw_deltas, key=lambda r: (r["delta_abs"], r["curr_ptw"]), reverse=True)[:TOP_GROWTH_ROWS]
    ptw_top_pct = sorted(
        [r for r in ptw_deltas if r["prev_ptw"] >= MIN_BASE_PTW_FOR_PCT and r["delta_pct"] is not None],
        key=lambda r: (r["delta_pct"], r["delta_abs"]),
        reverse=True,
    )[:TOP_GROWTH_ROWS]

    fav_top_abs = sorted(fav_deltas, key=lambda r: (r["delta_abs"], r["curr_favorites"]), reverse=True)[:TOP_GROWTH_ROWS]
    fav_top_pct = sorted(
        [r for r in fav_deltas if r["prev_favorites"] >= MIN_BASE_FAVS_FOR_PCT and r["delta_pct"] is not None],
        key=lambda r: (r["delta_pct"], r["delta_abs"]),
        reverse=True,
    )[:TOP_GROWTH_ROWS]

    return {
        "available": True,
        "label": window_label,
        "baseline_timestamp_utc": baseline_ts,
        "elapsed_hours": round(elapsed_hours, 2),
        "ptw_top_abs": ptw_top_abs,
        "ptw_top_pct": ptw_top_pct,
        "favorites_top_abs": fav_top_abs,
        "favorites_top_pct": fav_top_pct,
    }


def compute_changes_since_previous(
    latest_rows: dict[int, dict[str, Any]],
    prev_rows: dict[int, dict[str, Any]] | None,
) -> dict[str, Any]:
    """Identify newly added/removed shows, confirmed episodes, premiere date shifts, and eligibility edits."""
    if prev_rows is None:
        return {
            "has_previous": False,
            "new_entries": [],
            "removed_entries": [],
            "episode_changes": [],
            "premiere_changes": [],
            "eligibility_changes": [],
        }

    new_entries: list[dict[str, Any]] = []
    removed_entries: list[dict[str, Any]] = []
    episode_changes: list[dict[str, Any]] = []
    premiere_changes: list[dict[str, Any]] = []
    eligibility_changes: list[dict[str, Any]] = []

    for mal_id, cur in sorted(latest_rows.items(), key=lambda kv: sort_key_popularity(kv[1]), reverse=True):
        prev = prev_rows.get(mal_id)
        if prev is None:
            new_entries.append(
                {
                    "mal_id": mal_id,
                    "title": cur["title"],
                    "type": cur["type"],
                    "fal_eligible": cur["fal_eligible"],
                    "eligibility_note": cur["eligibility_note"],
                    "plan_to_watch": cur["plan_to_watch"],
                    "members": cur["members"],
                    "aired_from": cur["aired_from"],
                    "fal_premiere_week": cur["fal_premiere_week"],
                    "episodes": cur["episodes"],
                }
            )
            continue

        if prev["episodes"] != cur["episodes"]:
            episode_changes.append(
                {
                    "mal_id": mal_id,
                    "title": cur["title"],
                    "fal_eligible": cur["fal_eligible"],
                    "old_episodes": prev["episodes"],
                    "new_episodes": cur["episodes"],
                    "plan_to_watch": cur["plan_to_watch"],
                }
            )

        if prev["aired_from"] != cur["aired_from"] or prev["fal_premiere_week"] != cur["fal_premiere_week"]:
            premiere_changes.append(
                {
                    "mal_id": mal_id,
                    "title": cur["title"],
                    "fal_eligible": cur["fal_eligible"],
                    "old_aired_from": prev["aired_from"] or "TBA",
                    "new_aired_from": cur["aired_from"] or "TBA",
                    "old_fal_week": prev["fal_premiere_week"],
                    "new_fal_week": cur["fal_premiere_week"],
                    "plan_to_watch": cur["plan_to_watch"],
                }
            )

        if prev["fal_eligible"] != cur["fal_eligible"] or prev["eligibility_note"] != cur["eligibility_note"]:
            eligibility_changes.append(
                {
                    "mal_id": mal_id,
                    "title": cur["title"],
                    "old_eligible": prev["fal_eligible"],
                    "new_eligible": cur["fal_eligible"],
                    "old_note": prev["eligibility_note"],
                    "new_note": cur["eligibility_note"],
                }
            )

    for mal_id, prev in sorted(prev_rows.items(), key=lambda kv: sort_key_popularity(kv[1]), reverse=True):
        if mal_id not in latest_rows:
            removed_entries.append(
                {
                    "mal_id": mal_id,
                    "title": prev["title"],
                    "type": prev["type"],
                    "fal_eligible": prev["fal_eligible"],
                    "plan_to_watch": prev["plan_to_watch"],
                    "members": prev["members"],
                }
            )

    return {
        "has_previous": True,
        "new_entries": new_entries,
        "removed_entries": removed_entries,
        "episode_changes": episode_changes,
        "premiere_changes": premiere_changes,
        "eligibility_changes": eligibility_changes,
    }


def write_daily_growth_csv(
    snapshots: list[tuple[str, datetime, dict[int, dict[str, Any]]]],
    output_path: Path,
) -> int:
    """Build longitudinal daily time-series CSV (latest snapshot per UTC date per anime)."""
    # Group snapshots by UTC date (keep the latest snapshot on each UTC day)
    latest_per_day: dict[str, tuple[str, datetime, dict[int, dict[str, Any]]]] = {}
    for ts, dt, rows in snapshots:
        day_str = dt.strftime("%Y-%m-%d")
        latest_per_day[day_str] = (ts, dt, rows)

    ordered_days = sorted(latest_per_day.keys())

    first_seen: dict[int, tuple[datetime, dict[str, Any]]] = {}
    prev_seen: dict[int, dict[str, Any]] = {}
    out_rows: list[dict[str, Any]] = []

    for day_str in ordered_days:
        ts, dt, rows = latest_per_day[day_str]
        for mal_id in sorted(rows.keys()):
            r = rows[mal_id]
            if mal_id not in first_seen:
                first_seen[mal_id] = (dt, r)

            first_dt, first_row = first_seen[mal_id]
            prev_row = prev_seen.get(mal_id)

            cur_ptw = r["plan_to_watch"]
            cur_fav = r["favorites"]

            ptw_delta_prev: int | str = ""
            ptw_pct_prev: str = ""
            fav_delta_prev: int | str = ""
            fav_pct_prev: str = ""

            if prev_row is not None:
                p_ptw = prev_row["plan_to_watch"]
                if cur_ptw is not None and p_ptw is not None:
                    d = cur_ptw - p_ptw
                    ptw_delta_prev = d
                    if p_ptw > 0:
                        ptw_pct_prev = f"{(d / p_ptw) * 100.0:.2f}"
                p_fav = prev_row["favorites"]
                if cur_fav is not None and p_fav is not None:
                    d = cur_fav - p_fav
                    fav_delta_prev = d
                    if p_fav > 0:
                        fav_pct_prev = f"{(d / p_fav) * 100.0:.2f}"

            ptw_delta_first: int | str = ""
            ptw_pct_first: str = ""
            fav_delta_first: int | str = ""
            fav_pct_first: str = ""

            f_ptw = first_row["plan_to_watch"]
            if cur_ptw is not None and f_ptw is not None:
                d = cur_ptw - f_ptw
                ptw_delta_first = d
                if f_ptw > 0:
                    ptw_pct_first = f"{(d / f_ptw) * 100.0:.2f}"
            f_fav = first_row["favorites"]
            if cur_fav is not None and f_fav is not None:
                d = cur_fav - f_fav
                fav_delta_first = d
                if f_fav > 0:
                    fav_pct_first = f"{(d / f_fav) * 100.0:.2f}"

            days_since_first = round((dt - first_dt).total_seconds() / 86400.0, 2)

            out_rows.append(
                {
                    "date_utc": day_str,
                    "snapshot_timestamp_utc": ts,
                    "mal_id": mal_id,
                    "title": r["title"],
                    "type": r["type"],
                    "fal_eligible": str(r["fal_eligible"]),
                    "is_sequel": str(r["is_sequel"]),
                    "episodes": r["episodes"] if r["episodes"] is not None else "",
                    "aired_from": r["aired_from"],
                    "fal_premiere_week": r["fal_premiere_week"],
                    "plan_to_watch": cur_ptw if cur_ptw is not None else "",
                    "favorites": cur_fav if cur_fav is not None else "",
                    "fav_to_ptw_ratio": f"{r['fav_to_ptw_ratio']:.6f}" if r["fav_to_ptw_ratio"] is not None else "",
                    "members": r["members"] if r["members"] is not None else "",
                    "watching": r["watching"] if r["watching"] is not None else "",
                    "completed": r["completed"] if r["completed"] is not None else "",
                    "on_hold": r["on_hold"] if r["on_hold"] is not None else "",
                    "dropped": r["dropped"] if r["dropped"] is not None else "",
                    "score": f"{r['score']:.2f}" if r["score"] is not None else "",
                    "scored_by": r["scored_by"] if r["scored_by"] is not None else "",
                    "ptw_delta_prev_day": ptw_delta_prev,
                    "ptw_pct_prev_day": ptw_pct_prev,
                    "fav_delta_prev_day": fav_delta_prev,
                    "fav_pct_prev_day": fav_pct_prev,
                    "ptw_delta_since_first": ptw_delta_first,
                    "ptw_pct_since_first": ptw_pct_first,
                    "fav_delta_since_first": fav_delta_first,
                    "fav_pct_since_first": fav_pct_first,
                    "days_since_first_seen": days_since_first,
                }
            )
            prev_seen[mal_id] = r

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=DAILY_GROWTH_COLUMNS)
        writer.writeheader()
        writer.writerows(out_rows)
    return len(out_rows)


def sort_key_watching(row: dict[str, Any]) -> tuple[int, int, int]:
    watching = row["watching"] if row["watching"] is not None else -1
    ptw = row["plan_to_watch"] if row["plan_to_watch"] is not None else -1
    favs = row["favorites"] if row["favorites"] is not None else -1
    return (watching, ptw, favs)


def load_season_meta(season_dir: Path) -> dict[str, Any]:
    meta_path = season_dir / "season_meta.json"
    if not meta_path.exists():
        return {}
    try:
        return json.loads(meta_path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return {}


def build_summary_data(
    snapshots: list[tuple[str, datetime, dict[int, dict[str, Any]]]],
    season_cfg: SeasonConfig,
    season_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    if not snapshots:
        raise ValueError("No snapshots available in history CSV.")

    smeta = season_meta or {}
    earliest_ts, earliest_dt, earliest_rows = snapshots[0]
    latest_ts, latest_dt, latest_rows = snapshots[-1]
    prev_snapshot = snapshots[-2] if len(snapshots) >= 2 else None
    span_hours = (latest_dt - earliest_dt).total_seconds() / 3600.0
    reg_close_dt = parse_utc(season_cfg.registration_closes_utc)

    source_type = str(smeta.get("source_type") or "live_api")
    is_retrospective = source_type == "retrospective_sheet"
    max_watching = max((r["watching"] or 0) for r in latest_rows.values()) if latest_rows else 0
    is_aired_or_ended = is_retrospective or max_watching >= 5000
    rank_key = sort_key_watching if is_aired_or_ended else sort_key_popularity

    all_latest_sorted = sorted(latest_rows.values(), key=rank_key, reverse=True)
    eligible_shows = [r for r in all_latest_sorted if r["fal_eligible"]]
    borderline_shows = [
        r for r in all_latest_sorted if (not r["fal_eligible"]) and r["eligibility_note"].startswith("Borderline")
    ]
    blacklisted_shows = [
        r for r in all_latest_sorted if "blacklisted" in r["eligibility_note"].lower()
    ]
    ineligible_other_count = (
        len(all_latest_sorted) - len(eligible_shows) - len(borderline_shows) - len(blacklisted_shows)
    )

    # Rolling growth windows (24h, 3d, 7d, 14d)
    growth_windows: dict[str, Any] = {}
    for key, label, target_h, min_h, max_h in GROWTH_WINDOWS:
        matched = find_snapshot_for_window(snapshots, latest_dt, target_h, min_h, max_h)
        if matched is None:
            growth_windows[key] = {
                "available": False,
                "label": label,
                "reason": (
                    f"Insufficient history for {label.lower()} "
                    f"(need snapshot >= {int(min_h)}h old; current span: {span_hours:.1f}h across {len(snapshots)} snapshot(s))."
                ),
            }
        else:
            b_ts, _, b_rows, elapsed_h = matched
            growth_windows[key] = compute_growth_for_snapshot(latest_rows, b_rows, elapsed_h, b_ts, label)

    # Cumulative longitudinal growth since very first snapshot (always preserved!)
    if len(snapshots) >= 2:
        cumulative_growth = compute_growth_for_snapshot(
            latest_rows,
            earliest_rows,
            span_hours,
            earliest_ts,
            f"Cumulative Growth Since First Snapshot ({span_hours / 24.0:.1f} days)",
        )
    else:
        cumulative_growth = {
            "available": False,
            "label": "Cumulative Growth Since First Snapshot",
            "reason": "Only 1 baseline snapshot collected so far; cumulative growth starts on the next run.",
        }

    # Immediate delta since prior snapshot
    since_previous_growth: dict[str, Any] | None = None
    if prev_snapshot is not None:
        p_ts, p_dt, p_rows = prev_snapshot
        p_elapsed = (latest_dt - p_dt).total_seconds() / 3600.0
        since_previous_growth = compute_growth_for_snapshot(
            latest_rows, p_rows, p_elapsed, p_ts, f"Since Prior Snapshot ({p_elapsed:.1f}h)"
        )

    changes = compute_changes_since_previous(
        latest_rows, prev_snapshot[2] if prev_snapshot is not None else None
    )
    changed_premiere_ids = {c["mal_id"] for c in changes["premiere_changes"]}

    # Premiere week breakdown
    premiere_breakdown: dict[str, list[dict[str, Any]]] = {bucket: [] for bucket in PREMIERE_BUCKETS}
    for row in eligible_shows:
        bucket = row["fal_premiere_week"] if row["fal_premiere_week"] in premiere_breakdown else "TBA"
        premiere_breakdown[bucket].append(
            {
                "mal_id": row["mal_id"],
                "title": row["title"],
                "aired_from": row["aired_from"] or "TBA",
                "plan_to_watch": row["plan_to_watch"],
                "watching": row["watching"],
                "favorites": row["favorites"],
                "episodes": row["episodes"],
                "is_sequel": row["is_sequel"],
                "studios": row["studios"],
                "premiere_changed": row["mal_id"] in changed_premiere_ids,
            }
        )

    # Unknown episode count watchlist
    unknown_episodes_all = [r for r in eligible_shows if r["episodes"] is None]
    unknown_episodes_watchlist = [
        {
            "mal_id": r["mal_id"],
            "title": r["title"],
            "title_english": r["title_english"],
            "mal_url": r["mal_url"],
            "plan_to_watch": r["plan_to_watch"],
            "members": r["members"],
            "favorites": r["favorites"],
            "aired_from": r["aired_from"] or "TBA",
            "fal_premiere_week": r["fal_premiere_week"],
            "studios": r["studios"],
            "source": r["source"],
            "is_sequel": r["is_sequel"],
        }
        for r in unknown_episodes_all[:TOP_UNKNOWN_EPISODES_ROWS]
    ]

    snapshot_timestamps = [ts for ts, _, _ in snapshots]
    unique_utc_dates = sorted({dt.strftime("%Y-%m-%d") for _, dt, _ in snapshots})
    ace_threshold = int(smeta.get("ace_threshold") or season_cfg.ace_threshold)
    season_status = str(
        smeta.get("season_status")
        or ("preseason" if (reg_close_dt - latest_dt).total_seconds() > 0 else "ongoing")
    )

    longitudinal_files: dict[str, str] = {
        "shows_csv": f"data/{season_cfg.slug}/shows.csv",
        "history_csv": f"data/{season_cfg.slug}/history.csv",
        "daily_growth_csv": f"data/{season_cfg.slug}/daily_growth.csv",
        "raw_shows_url": f"{RAW_REPO_BASE}/data/{season_cfg.slug}/shows.csv",
        "raw_history_url": f"{RAW_REPO_BASE}/data/{season_cfg.slug}/history.csv",
        "raw_daily_growth_url": f"{RAW_REPO_BASE}/data/{season_cfg.slug}/daily_growth.csv",
    }
    if is_retrospective:
        longitudinal_files["fal_weekly_csv"] = f"data/{season_cfg.slug}/fal_weekly.csv"
        longitudinal_files["raw_fal_weekly_url"] = f"{RAW_REPO_BASE}/data/{season_cfg.slug}/fal_weekly.csv"

    return {
        "metadata": {
            "season_slug": season_cfg.slug,
            "season": season_cfg.display_name,
            "year": season_cfg.year,
            "season_name": season_cfg.season,
            "source_type": source_type,
            "source_sheet_url": smeta.get("source_sheet_url"),
            "is_fakefal": bool(smeta.get("is_fakefal", False)),
            "participants": smeta.get("participants"),
            "season_status": season_status,
            "leaderboard_ranked_by": "watching" if is_aired_or_ended else "plan_to_watch",
            "dates_estimated": False if is_retrospective else season_cfg.dates_estimated,
            "latest_timestamp_utc": latest_ts,
            "earliest_timestamp_utc": earliest_ts,
            "total_snapshots": len(snapshots),
            "unique_utc_dates_count": len(unique_utc_dates),
            "history_span_hours": round(span_hours, 2),
            "history_span_days": round(span_hours / 24.0, 2),
            "total_tracked_entries": len(all_latest_sorted),
            "eligible_count": len(eligible_shows),
            "borderline_count": len(borderline_shows),
            "blacklisted_count": len(blacklisted_shows),
            "other_ineligible_count": ineligible_other_count,
            "unknown_episodes_eligible_count": len(unknown_episodes_all),
            "fal_milestones_utc": {
                "registration_opens": season_cfg.registration_opens_utc,
                "registration_closes": smeta.get("season_start_utc") or season_cfg.registration_closes_utc,
                "week_1_cutoff_date": season_cfg.week_1_cutoff_date,
                "week_2_cutoff_date": season_cfg.week_2_cutoff_date,
                "week_5_dq_cutoff_date": season_cfg.week_5_dq_cutoff_date,
                "game_ends": smeta.get("season_end_utc") or season_cfg.game_ends_utc,
                "ace_threshold": ace_threshold,
            },
            "days_until_registration_close": round((reg_close_dt - latest_dt).total_seconds() / 86400.0, 2),
            "longitudinal_files": longitudinal_files,
            "snapshot_timestamps_utc": snapshot_timestamps,
        },
        "leaderboard_eligible": eligible_shows,
        "borderline_shows": borderline_shows,
        "blacklisted_shows": blacklisted_shows,
        "growth_windows": growth_windows,
        "cumulative_growth": cumulative_growth,
        "since_previous_growth": since_previous_growth,
        "premiere_week_breakdown": premiere_breakdown,
        "unknown_episodes_watchlist": unknown_episodes_watchlist,
        "changes_since_previous": changes,
    }


def esc(val: Any) -> str:
    return str(val).replace("|", "\\|").replace("\n", " ").strip()


def fmt_int(val: int | None, fallback: str = "—") -> str:
    return f"{val:,}" if val is not None else fallback


def fmt_signed_int(val: int | None) -> str:
    if val is None:
        return "—"
    return f"+{val:,}" if val >= 0 else f"{val:,}"


def fmt_signed_pct(val: float | None) -> str:
    if val is None:
        return "—"
    return f"+{val:.2f}%" if val >= 0 else f"{val:.2f}%"


def fmt_ratio_pct(val: float | None) -> str:
    if val is None:
        return "—"
    return f"{val * 100.0:.2f}%"


def render_growth_section(lines: list[str], block: dict[str, Any]) -> None:
    label = block["label"]
    if not block.get("available"):
        lines.append(f"### {label}")
        lines.append(f"_{block['reason']}_")
        lines.append("")
        return

    elapsed_h = block["elapsed_hours"]
    base_ts = block["baseline_timestamp_utc"]
    lines.append(f"### {label} (vs. `{base_ts}`, Δ `{elapsed_h:.1f}h`)")
    lines.append("")

    lines.append("#### Top PTW Risers — Absolute")
    if block["ptw_top_abs"]:
        lines.append("| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |")
        lines.append("| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |")
        for idx, r in enumerate(block["ptw_top_abs"], start=1):
            est_wk = r.get("est_weekly_ptw")
            flag = " 🔥" if (est_wk is not None and est_wk >= 5000) else (" ⭐" if (est_wk is not None and est_wk >= 2000) else "")
            lines.append(
                f"| {idx} | {esc(r['title'])}{flag} | {fmt_int(r['curr_ptw'])} | "
                f"{fmt_signed_int(r['delta_abs'])} | {fmt_signed_pct(r['delta_pct'])} | "
                f"{fmt_signed_int(est_wk)} | {'Yes' if r['is_sequel'] else 'No'} | {esc(r['fal_premiere_week'])} |"
            )
    else:
        lines.append("_No overlapping PTW records in this window._")
    lines.append("")

    lines.append(f"#### Top PTW Risers — Percentage (Baseline PTW >= {MIN_BASE_PTW_FOR_PCT:,})")
    if block["ptw_top_pct"]:
        lines.append("| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |")
        lines.append("| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |")
        for idx, r in enumerate(block["ptw_top_pct"], start=1):
            lines.append(
                f"| {idx} | {esc(r['title'])} | {fmt_int(r['prev_ptw'])} | {fmt_int(r['curr_ptw'])} | "
                f"{fmt_signed_int(r['delta_abs'])} | {fmt_signed_pct(r['delta_pct'])} | "
                f"{'Yes' if r['is_sequel'] else 'No'} | {esc(r['fal_premiere_week'])} |"
            )
    else:
        lines.append("_No shows met the minimum PTW baseline in this window._")
    lines.append("")

    lines.append("#### Top Favorites Risers — Absolute")
    if block["favorites_top_abs"]:
        lines.append("| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |")
        lines.append("| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |")
        for idx, r in enumerate(block["favorites_top_abs"], start=1):
            lines.append(
                f"| {idx} | {esc(r['title'])} | {fmt_int(r['curr_favorites'])} | "
                f"{fmt_signed_int(r['delta_abs'])} | {fmt_signed_pct(r['delta_pct'])} | "
                f"{fmt_int(r['curr_ptw'])} | {'Yes' if r['is_sequel'] else 'No'} | {esc(r['fal_premiere_week'])} |"
            )
    else:
        lines.append("_No overlapping favorites records in this window._")
    lines.append("")

    lines.append(f"#### Top Favorites Risers — Percentage (Baseline Favs >= {MIN_BASE_FAVS_FOR_PCT:,})")
    if block["favorites_top_pct"]:
        lines.append("| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |")
        lines.append("| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |")
        for idx, r in enumerate(block["favorites_top_pct"], start=1):
            lines.append(
                f"| {idx} | {esc(r['title'])} | {fmt_int(r['prev_favorites'])} | {fmt_int(r['curr_favorites'])} | "
                f"{fmt_signed_int(r['delta_abs'])} | {fmt_signed_pct(r['delta_pct'])} | "
                f"{'Yes' if r['is_sequel'] else 'No'} | {esc(r['fal_premiere_week'])} |"
            )
    else:
        lines.append("_No shows met the minimum favorites baseline in this window._")
    lines.append("")


def render_markdown(summary: dict[str, Any]) -> str:
    meta = summary["metadata"]
    milestones = meta["fal_milestones_utc"]
    est_badge = " _(auto-estimated until official MAL rules publish)_" if meta["dates_estimated"] else ""
    is_retro = meta.get("source_type") == "retrospective_sheet"
    ranked_by_watching = meta.get("leaderboard_ranked_by") == "watching"
    lines: list[str] = []

    if is_retro:
        ff_tag = " (FakeFAL)" if meta.get("is_fakefal") else ""
        lines.append(f"# {meta['season']} FAL{ff_tag} — Retrospective Season Summary")
    else:
        lines.append(f"# {meta['season']} FAL — Latest MAL Pre-Season Summary")
    lines.append("")
    lines.append("## Snapshot Overview")
    lines.append(f"- **Season Folder:** `data/{meta['season_slug']}/` (`{meta.get('source_type', 'live_api')}` | status: `{meta.get('season_status', 'preseason')}`)")
    if is_retro and meta.get("source_sheet_url"):
        part_str = f"{meta['participants']:,}" if meta.get("participants") else "Unknown"
        lines.append(f"- **Source Archive:** [Shared FAL Spreadsheet]({meta['source_sheet_url']}) | Participants: `{part_str}` | Ace Cap: **`{milestones['ace_threshold']:,}`**")
    lines.append(f"- **Latest Snapshot (UTC):** `{meta['latest_timestamp_utc']}`")
    lines.append(
        f"- **Longitudinal History Preserved:** `{meta['total_snapshots']}` total snapshots across "
        f"`{meta['unique_utc_dates_count']}` UTC day(s) (`{meta['earliest_timestamp_utc']}` → `{meta['latest_timestamp_utc']}`, "
        f"span `{meta['history_span_days']:.2f}` days / `{meta['history_span_hours']:.1f}` hours)"
    )
    lines.append(
        f"- **Tracked {meta['season']} Entries:** `{meta['total_tracked_entries']}` total "
        f"(`{meta['eligible_count']}` eligible, `{meta['borderline_count']}` borderline/verify, "
        f"`{meta['blacklisted_count']}` blacklisted, `{meta['other_ineligible_count']}` other ineligible)"
    )
    if not is_retro:
        lines.append(
            f"- **Key {meta['season']} FAL Milestones{est_badge}:** Registration opens `{milestones['registration_opens']}`, "
            f"closes **`{milestones['registration_closes']}`** "
            f"(`{meta['days_until_registration_close']:.1f}` days left), "
            f"Week 1 cutoff `{milestones['week_1_cutoff_date']}`, "
            f"Ace Cap = **`{milestones['ace_threshold']:,}`** Watching+Completed."
        )
    else:
        lines.append(
            f"- **Season Window (UTC):** `{milestones['registration_closes']}` → `{milestones['game_ends']}` | "
            f"Ace Cap = **`{milestones['ace_threshold']:,}`** Watching+Completed."
        )
    extra_weekly = (
        f" | [`fal_weekly.csv`]({meta['longitudinal_files']['raw_fal_weekly_url']}) (weekly FAL points & discussion)"
        if "raw_fal_weekly_url" in meta["longitudinal_files"]
        else ""
    )
    lines.append(
        f"- **Full Longitudinal Datasets:** [`shows.csv`]({meta['longitudinal_files']['raw_shows_url']}) (metadata) | "
        f"[`history.csv`]({meta['longitudinal_files']['raw_history_url']}) (slim append-only snapshots) | "
        f"[`daily_growth.csv`]({meta['longitudinal_files']['raw_daily_growth_url']}) "
        f"(daily time-series){extra_weekly}. Query arbitrary dates via `python scripts/query_history.py --season {meta['season_slug']} --days-ago 5`."
    )
    lines.append("")

    # 1. Leaderboard
    if ranked_by_watching:
        lines.append("## 1. Leaderboard — FAL Eligible Shows (Ranked by Watching + Completed)")
        lines.append("")
        lines.append("| # | Title (MAL ID) | Watching (W+C) | PTW | Dropped | Favs | Score | Seq? | Eps | FAL Week |")
        lines.append("| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |")
        for idx, r in enumerate(summary["leaderboard_eligible"], start=1):
            eps_str = str(r["episodes"]) if r["episodes"] is not None else "?"
            score_str = f"{r['score']:.2f}" if r["score"] is not None else "—"
            title_cell = (
                f"[{esc(r['title'])}]({r['mal_url']}) (`{r['mal_id']}`)"
                if r["mal_url"]
                else f"{esc(r['title'])} (`{r['mal_id']}`)"
            )
            lines.append(
                f"| {idx} | {title_cell} | {fmt_int(r['watching'])} | {fmt_int(r['plan_to_watch'])} | "
                f"{fmt_int(r['dropped'])} | {fmt_int(r['favorites'])} | {score_str} | "
                f"{'Yes' if r['is_sequel'] else 'No'} | {eps_str} | {esc(r['fal_premiere_week'])} |"
            )
    else:
        lines.append("## 1. Leaderboard — FAL Eligible Shows (Ranked by Plan-to-Watch)")
        lines.append("")
        lines.append(
            "| # | Title (MAL ID) | PTW | Members | Favs | Fav/PTW | Seq? | Eps | Aired From | FAL Week | Studios | Source |"
        )
        lines.append(
            "| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: | :---: | :---: | :--- | :--- |"
        )
        for idx, r in enumerate(summary["leaderboard_eligible"], start=1):
            eps_str = str(r["episodes"]) if r["episodes"] is not None else "?"
            aired_str = r["aired_from"] if r["aired_from"] else "TBA"
            title_cell = (
                f"[{esc(r['title'])}]({r['mal_url']}) (`{r['mal_id']}`)"
                if r["mal_url"]
                else f"{esc(r['title'])} (`{r['mal_id']}`)"
            )
            if r["eligibility_note"] != "Eligible":
                title_cell += f" _[{esc(r['eligibility_note'])}]_"
            lines.append(
                f"| {idx} | {title_cell} | {fmt_int(r['plan_to_watch'])} | {fmt_int(r['members'])} | "
                f"{fmt_int(r['favorites'])} | {fmt_ratio_pct(r['fav_to_ptw_ratio'])} | "
                f"{'Yes' if r['is_sequel'] else 'No'} | {eps_str} | {aired_str} | "
                f"{esc(r['fal_premiere_week'])} | {esc(r['studios'] or 'TBA')} | {esc(r['source'] or 'Unknown')} |"
            )
    lines.append("")

    if summary["borderline_shows"]:
        lines.append("### Borderline Shows — Verify on Official FAL Registration Page")
        lines.append("_Only select ONAs (and full-length TV series) are eligible — verify high-PTW entries below once registration opens._")
        lines.append("")
        lines.append("| Title (MAL ID) | Type | PTW | Members | Favs | Eps | Aired From | FAL Week | Note |")
        lines.append("| :--- | :---: | ---: | ---: | ---: | :---: | :---: | :---: | :--- |")
        for r in summary["borderline_shows"][:20]:
            eps_str = str(r["episodes"]) if r["episodes"] is not None else "?"
            aired_str = r["aired_from"] if r["aired_from"] else "TBA"
            lines.append(
                f"| {esc(r['title'])} (`{r['mal_id']}`) | {esc(r['type'])} | {fmt_int(r['plan_to_watch'])} | "
                f"{fmt_int(r['members'])} | {fmt_int(r['favorites'])} | {eps_str} | {aired_str} | "
                f"{esc(r['fal_premiere_week'])} | {esc(r['eligibility_note'])} |"
            )
        lines.append("")

    if summary["blacklisted_shows"]:
        lines.append(f"### Explicitly Blacklisted {meta['season']} Shows (Ineligible per FAL Rules)")
        for r in summary["blacklisted_shows"]:
            extra_stat = f"Watching: `{fmt_int(r['watching'])}`, " if ranked_by_watching else ""
            lines.append(
                f"- **{esc(r['title'])}** (`{r['mal_id']}`) — {extra_stat}Members: `{fmt_int(r['members'])}`, "
                f"Favs: `{fmt_int(r['favorites'])}`, Aired: `{r['aired_from'] or 'TBA'}`"
            )
        lines.append("")

    # 2. Growth Velocity Tables
    lines.append("## 2. Growth Velocity Tables (Eligible Shows)")
    lines.append("_Legend: 🔥 = annualized weekly pace >= 5,000 PTW/wk (breakout trigger); ⭐ = >= 2,000 PTW/wk (watchlist trigger)._")
    lines.append("")
    for key, _, _, _, _ in GROWTH_WINDOWS:
        render_growth_section(lines, summary["growth_windows"][key])

    render_growth_section(lines, summary["cumulative_growth"])

    if not summary["growth_windows"]["24h"]["available"] and summary["since_previous_growth"] is not None:
        render_growth_section(lines, summary["since_previous_growth"])

    # 3. Premiere Week Breakdown
    lines.append("## 3. Premiere Week Breakdown (Eligible Shows)")
    lines.append(
        f"_Boundaries: **Week 1** `<= {milestones['week_1_cutoff_date']}`, "
        f"**Week 2** `<= {milestones['week_2_cutoff_date']}`, "
        f"**Week 3+** `> {milestones['week_2_cutoff_date']}` "
        f"(after `{milestones['week_5_dq_cutoff_date']}` = Week 5 DQ risk), **TBA** = exact day unconfirmed._"
    )
    lines.append("")
    premiere_changes = summary["changes_since_previous"]["premiere_changes"]
    if premiere_changes:
        lines.append("### ⚠️ Premiere Date / FAL Week Changes Since Prior Snapshot")
        for c in premiere_changes:
            lines.append(
                f"- **{esc(c['title'])}** (`{c['mal_id']}`): "
                f"`{c['old_aired_from']}` ({c['old_fal_week']}) → **`{c['new_aired_from']}` ({c['new_fal_week']})** "
                f"(PTW: `{fmt_int(c['plan_to_watch'])}`)"
            )
        lines.append("")

    for bucket in PREMIERE_BUCKETS:
        items = summary["premiere_week_breakdown"][bucket]
        lines.append(f"### {bucket} ({len(items)} eligible shows)")
        if not items:
            lines.append("_None currently scheduled in this bucket._")
            lines.append("")
            continue
        lines.append("| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |")
        lines.append("| :--- | :---: | ---: | ---: | :---: | :---: | :--- |")
        for r in items:
            changed_tag = " 🆕" if r["premiere_changed"] else ""
            eps_str = str(r["episodes"]) if r["episodes"] is not None else "?"
            lines.append(
                f"| {esc(r['title'])}{changed_tag} | {esc(r['aired_from'])} | {fmt_int(r['plan_to_watch'])} | "
                f"{fmt_int(r['favorites'])} | {eps_str} | {'Yes' if r['is_sequel'] else 'No'} | {esc(r['studios'] or 'TBA')} |"
            )
        lines.append("")

    # 4. Unknown Episode Count Watchlist
    if not is_retro:
        lines.append("## 4. Unknown Episode Count Watchlist (Top Eligible Shows)")
        lines.append(
            f"_Showing top `{len(summary['unknown_episodes_watchlist'])}` of `{meta['unknown_episodes_eligible_count']}` "
            "eligible shows where MAL `episodes` is still unknown/null — target list for daily research "
            "(official announcements, Blu-ray listings, `SugoiLITE` / reliable leaks)._"
        )
        lines.append("")
        if summary["unknown_episodes_watchlist"]:
            lines.append("| # | Title (MAL ID) | PTW | Favs | Seq? | Aired From | FAL Week | Studios | Source |")
            lines.append("| :---: | :--- | ---: | ---: | :---: | :---: | :---: | :--- | :--- |")
            for idx, r in enumerate(summary["unknown_episodes_watchlist"], start=1):
                lines.append(
                    f"| {idx} | {esc(r['title'])} (`{r['mal_id']}`) | {fmt_int(r['plan_to_watch'])} | "
                    f"{fmt_int(r['favorites'])} | {'Yes' if r['is_sequel'] else 'No'} | "
                    f"{esc(r['aired_from'])} | {esc(r['fal_premiere_week'])} | "
                    f"{esc(r['studios'] or 'TBA')} | {esc(r['source'] or 'Unknown')} |"
                )
        else:
            lines.append("_All eligible shows currently have confirmed episode counts on MAL._")
        lines.append("")

    # 5. New / Changed Entries
    lines.append("## 5. New & Changed Entries Since Previous Snapshot")
    changes = summary["changes_since_previous"]
    if not changes["has_previous"]:
        lines.append("_Initial baseline snapshot — no prior snapshot to diff against yet._")
        lines.append("")
    else:
        any_change = any(
            changes[k]
            for k in ("new_entries", "removed_entries", "episode_changes", "premiere_changes", "eligibility_changes")
        )
        if not any_change:
            lines.append("_No new shows, removed entries, episode updates, premiere date changes, or eligibility changes since the previous snapshot._")
            lines.append("")
        else:
            if changes["new_entries"]:
                lines.append(f"### Newly Added Shows ({len(changes['new_entries'])})")
                for r in changes["new_entries"]:
                    lines.append(
                        f"- **{esc(r['title'])}** (`{r['mal_id']}`, {esc(r['type'])}) — "
                        f"Eligible: `{r['fal_eligible']}` ({esc(r['eligibility_note'])}), "
                        f"PTW: `{fmt_int(r['plan_to_watch'])}`, Members: `{fmt_int(r['members'])}`, "
                        f"Aired: `{r['aired_from'] or 'TBA'}` ({esc(r['fal_premiere_week'])}), "
                        f"Eps: `{r['episodes'] if r['episodes'] is not None else '?'}`"
                    )
                lines.append("")

            if changes["removed_entries"]:
                lines.append(f"### Removed from {meta['season']} Listing ({len(changes['removed_entries'])})")
                for r in changes["removed_entries"]:
                    lines.append(
                        f"- **{esc(r['title'])}** (`{r['mal_id']}`, {esc(r['type'])}) — "
                        f"Prior PTW: `{fmt_int(r['plan_to_watch'])}`, Members: `{fmt_int(r['members'])}`"
                    )
                lines.append("")

            if changes["episode_changes"]:
                lines.append(f"### Newly Confirmed / Changed Episode Counts ({len(changes['episode_changes'])})")
                for c in changes["episode_changes"]:
                    old_ep = c["old_episodes"] if c["old_episodes"] is not None else "Unknown"
                    new_ep = c["new_episodes"] if c["new_episodes"] is not None else "Unknown"
                    lines.append(
                        f"- **{esc(c['title'])}** (`{c['mal_id']}`): `{old_ep}` → **`{new_ep}`** "
                        f"(Eligible: `{c['fal_eligible']}`, PTW: `{fmt_int(c['plan_to_watch'])}`)"
                    )
                lines.append("")

            if changes["premiere_changes"]:
                lines.append(f"### Premiere Date / FAL Week Updates ({len(changes['premiere_changes'])})")
                for c in changes["premiere_changes"]:
                    lines.append(
                        f"- **{esc(c['title'])}** (`{c['mal_id']}`): "
                        f"`{c['old_aired_from']}` ({c['old_fal_week']}) → **`{c['new_aired_from']}` ({c['new_fal_week']})**"
                    )
                lines.append("")

            if changes["eligibility_changes"]:
                lines.append(f"### Eligibility Status Updates ({len(changes['eligibility_changes'])})")
                for c in changes["eligibility_changes"]:
                    lines.append(
                        f"- **{esc(c['title'])}** (`{c['mal_id']}`): "
                        f"`{c['old_eligible']}` ({esc(c['old_note'])}) → **`{c['new_eligible']}` ({esc(c['new_note'])})**"
                    )
                lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def update_master_index(data_root: Path = DATA_ROOT, config_path: Path = CONFIG_PATH) -> Path:
    """Scan all data/<season>/ subdirectories chronologically and regenerate data/index.json."""
    global_enabled, enabled_seasons = get_enabled_seasons(config_path)
    enabled_slugs = {s.slug for s in enabled_seasons}

    seasons_index: list[dict[str, Any]] = []
    if data_root.exists():
        subdirs = [p for p in data_root.iterdir() if p.is_dir()]

        def _dir_sort_key(p: Path) -> tuple[int, int, str]:
            try:
                yr, ord_idx = season_sort_key(p.name)
                return (yr, ord_idx, p.name)
            except ValueError:
                return (9999, 99, p.name)

        for subdir in sorted(subdirs, key=_dir_sort_key):
            summary_json = subdir / "latest_summary.json"
            history_csv = subdir / "history.csv"
            if not summary_json.exists() and not history_csv.exists():
                continue
            slug = subdir.name
            meta: dict[str, Any] = {}
            if summary_json.exists():
                try:
                    meta = json.loads(summary_json.read_text(encoding="utf-8")).get("metadata") or {}
                except Exception:  # noqa: BLE001
                    meta = {}
            smeta = load_season_meta(subdir)
            files_map = {
                "shows_csv": f"data/{slug}/shows.csv",
                "history_csv": f"data/{slug}/history.csv",
                "daily_growth_csv": f"data/{slug}/daily_growth.csv",
                "latest_summary_md": f"data/{slug}/latest_summary.md",
                "latest_summary_json": f"data/{slug}/latest_summary.json",
            }
            raw_map = {k: f"{RAW_REPO_BASE}/{v}" for k, v in files_map.items()}
            if (subdir / "fal_weekly.csv").exists():
                files_map["fal_weekly_csv"] = f"data/{slug}/fal_weekly.csv"
                raw_map["fal_weekly_csv"] = f"{RAW_REPO_BASE}/data/{slug}/fal_weekly.csv"
            if (subdir / "season_meta.json").exists():
                files_map["season_meta_json"] = f"data/{slug}/season_meta.json"
                raw_map["season_meta_json"] = f"{RAW_REPO_BASE}/data/{slug}/season_meta.json"

            seasons_index.append(
                {
                    "season_slug": slug,
                    "display_name": meta.get("season", slug),
                    "source_type": meta.get("source_type") or smeta.get("source_type") or "live_api",
                    "season_status": meta.get("season_status") or smeta.get("season_status") or "preseason",
                    "is_fakefal": bool(meta.get("is_fakefal", smeta.get("is_fakefal", False))),
                    "participants": meta.get("participants", smeta.get("participants")),
                    "ace_threshold": (meta.get("fal_milestones_utc") or {}).get("ace_threshold")
                    or smeta.get("ace_threshold"),
                    "enabled_in_config": slug in enabled_slugs,
                    "total_snapshots": meta.get("total_snapshots", 0),
                    "unique_utc_dates_count": meta.get("unique_utc_dates_count", 0),
                    "earliest_timestamp_utc": meta.get("earliest_timestamp_utc"),
                    "latest_timestamp_utc": meta.get("latest_timestamp_utc"),
                    "history_span_days": meta.get("history_span_days", 0.0),
                    "eligible_count": meta.get("eligible_count", 0),
                    "files": files_map,
                    "raw_urls": raw_map,
                }
            )

    payload = {
        "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "tracking_enabled": global_enabled,
        "enabled_seasons": sorted(enabled_slugs, key=season_sort_key),
        "total_seasons_in_database": len(seasons_index),
        "seasons": seasons_index,
    }
    index_path = data_root / "index.json"
    data_root.mkdir(parents=True, exist_ok=True)
    index_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return index_path


def run_for_season(
    season_cfg: SeasonConfig,
    input_override: Path | None = None,
    shows_override: Path | None = None,
    output_md_override: Path | None = None,
    output_json_override: Path | None = None,
    output_daily_override: Path | None = None,
) -> int:
    csv_path = input_override or season_cfg.history_csv
    shows_path = shows_override or (csv_path.parent / "shows.csv" if input_override else season_cfg.shows_csv)
    md_path = output_md_override or season_cfg.latest_summary_md
    json_path = output_json_override or season_cfg.latest_summary_json
    daily_path = output_daily_override or season_cfg.daily_growth_csv

    snapshots = load_snapshots(csv_path, shows_path=shows_path)
    smeta = load_season_meta(csv_path.parent)
    summary = build_summary_data(snapshots, season_cfg, season_meta=smeta)

    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)

    daily_rows = write_daily_growth_csv(snapshots, daily_path)
    json_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(summary), encoding="utf-8")

    print(
        f"[{season_cfg.slug}] Generated {md_path}, {json_path}, and {daily_path} "
        f"(snapshots={summary['metadata']['total_snapshots']}, "
        f"eligible={summary['metadata']['eligible_count']}, daily_rows={daily_rows})."
    )
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build FAL summary Markdown, JSON, and daily longitudinal CSV.")
    parser.add_argument(
        "--season",
        type=str,
        default=None,
        help="Season slug to summarize, e.g. 'winter_2027' or 'summer_2027'",
    )
    parser.add_argument(
        "--all-enabled",
        action="store_true",
        help="Summarize all active seasons in config/seasons.json that have history.csv",
    )
    parser.add_argument(
        "--all-existing",
        action="store_true",
        help="Rebuild summaries for every season subfolder in data/ that has history.csv",
    )
    parser.add_argument("--input", type=Path, default=None, help="Optional custom history.csv path")
    parser.add_argument("--shows-input", type=Path, default=None, help="Optional custom shows.csv path")
    parser.add_argument("--output-md", type=Path, default=None, help="Optional custom summary Markdown path")
    parser.add_argument("--output-json", type=Path, default=None, help="Optional custom summary JSON path")
    parser.add_argument("--output-daily", type=Path, default=None, help="Optional custom daily growth CSV path")
    parser.add_argument("--skip-index", action="store_true", help="Do not rewrite data/index.json")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if args.all_existing:
        if DATA_ROOT.exists():
            for subdir in sorted(p for p in DATA_ROOT.iterdir() if p.is_dir()):
                if (subdir / "history.csv").exists():
                    scfg = resolve_season_config(subdir.name, config_path=CONFIG_PATH)
                    run_for_season(scfg)
        if not args.skip_index:
            update_master_index(DATA_ROOT, CONFIG_PATH)
        return 0

    if args.all_enabled:
        _, enabled_seasons = get_enabled_seasons(CONFIG_PATH)
        for scfg in enabled_seasons:
            if scfg.history_csv.exists():
                run_for_season(scfg)
            else:
                print(f"[{scfg.slug}] Skipping summary: {scfg.history_csv} does not exist yet.")
        if not args.skip_index:
            update_master_index(DATA_ROOT, CONFIG_PATH)
        return 0

    season_cfg = resolve_season_config(args.season, config_path=CONFIG_PATH)
    rc = run_for_season(
        season_cfg,
        input_override=args.input,
        shows_override=args.shows_input,
        output_md_override=args.output_md,
        output_json_override=args.output_json,
        output_daily_override=args.output_daily,
    )
    if rc == 0 and not args.skip_index and args.input is None:
        update_master_index(DATA_ROOT, CONFIG_PATH)
    return rc


if __name__ == "__main__":
    sys.exit(main())

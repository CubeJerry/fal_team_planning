#!/usr/bin/env python3
"""Generate compact, AI-readable Winter 2027 FAL summary files from MAL history CSV.

Reads data/winter_2027_history.csv and writes:
  - data/latest_summary.md
  - data/latest_summary.json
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

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
HISTORY_CSV_PATH = DATA_DIR / "winter_2027_history.csv"
SUMMARY_MD_PATH = DATA_DIR / "latest_summary.md"
SUMMARY_JSON_PATH = DATA_DIR / "latest_summary.json"

# Key Winter 2027 FAL milestones (from docs/winter_2027_rules.md)
FAL_REG_OPEN_UTC = datetime(2026, 12, 14, 1, 0, tzinfo=timezone.utc)
FAL_REG_CLOSE_UTC = datetime(2027, 1, 3, 22, 0, tzinfo=timezone.utc)
FAL_WEEK1_CUTOFF_UTC = datetime(2027, 1, 10, 22, 0, tzinfo=timezone.utc)
FAL_ACE_THRESHOLD = 55_000

# Growth windows: (key, label, target_hours, min_hours, max_hours)
GROWTH_WINDOWS = [
    ("24h", "24-Hour Growth", 24.0, 12.0, 42.0),
    ("3d", "3-Day Growth", 72.0, 48.0, 108.0),
    ("7d", "7-Day Growth", 168.0, 120.0, 228.0),
]

MIN_BASE_PTW_FOR_PCT = 500
MIN_BASE_FAVS_FOR_PCT = 20
TOP_GROWTH_ROWS = 15
TOP_UNKNOWN_EPISODES_ROWS = 30
PREMIERE_BUCKETS = ["Week 1", "Week 2", "Week 3+", "TBA"]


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


def normalize_row(raw: dict[str, str]) -> dict[str, Any]:
    ptw = parse_int(raw.get("plan_to_watch"))
    favs = parse_int(raw.get("favorites"))
    ratio = parse_float(raw.get("fav_to_ptw_ratio"))
    if ratio is None and ptw and ptw > 0 and favs is not None:
        ratio = round(favs / ptw, 6)

    return {
        "timestamp_utc": (raw.get("timestamp_utc") or "").strip(),
        "mal_id": parse_int(raw.get("mal_id")),
        "title": (raw.get("title") or "").strip(),
        "title_english": (raw.get("title_english") or "").strip(),
        "mal_url": (raw.get("mal_url") or "").strip(),
        "type": (raw.get("type") or "").strip(),
        "source": (raw.get("source") or "").strip(),
        "studios": (raw.get("studios") or "").strip(),
        "duration": (raw.get("duration") or "").strip(),
        "is_sequel": parse_bool(raw.get("is_sequel")),
        "episodes": parse_int(raw.get("episodes")),
        "aired_from": (raw.get("aired_from") or "").strip(),
        "fal_premiere_week": (raw.get("fal_premiere_week") or "TBA").strip() or "TBA",
        "fal_eligible": parse_bool(raw.get("fal_eligible")),
        "eligibility_note": (raw.get("eligibility_note") or "").strip(),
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


def load_snapshots(csv_path: Path) -> list[tuple[str, datetime, dict[int, dict[str, Any]]]]:
    """Load CSV grouped into chronologically ordered snapshots."""
    if not csv_path.exists():
        raise FileNotFoundError(f"History CSV not found: {csv_path}")

    by_ts: dict[str, dict[int, dict[str, Any]]] = defaultdict(dict)
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for raw in reader:
            row = normalize_row(raw)
            ts = row["timestamp_utc"]
            mal_id = row["mal_id"]
            if not ts or mal_id is None:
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
            # Weeklyized velocity estimate for Moozooh breakout heuristics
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


def build_summary_data(snapshots: list[tuple[str, datetime, dict[int, dict[str, Any]]]]) -> dict[str, Any]:
    if not snapshots:
        raise ValueError("No snapshots available in history CSV.")

    earliest_ts, earliest_dt, _ = snapshots[0]
    latest_ts, latest_dt, latest_rows = snapshots[-1]
    prev_snapshot = snapshots[-2] if len(snapshots) >= 2 else None
    span_hours = (latest_dt - earliest_dt).total_seconds() / 3600.0

    all_latest_sorted = sorted(latest_rows.values(), key=sort_key_popularity, reverse=True)
    eligible_shows = [r for r in all_latest_sorted if r["fal_eligible"]]
    borderline_shows = [
        r for r in all_latest_sorted if (not r["fal_eligible"]) and r["eligibility_note"].startswith("Borderline")
    ]
    blacklisted_shows = [
        r for r in all_latest_sorted if "Explicitly blacklisted" in r["eligibility_note"]
    ]
    ineligible_other_count = len(all_latest_sorted) - len(eligible_shows) - len(borderline_shows) - len(blacklisted_shows)

    # Growth windows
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
            growth_windows[key] = compute_growth_for_snapshot(
                latest_rows, b_rows, elapsed_h, b_ts, label
            )

    # Also compute immediate delta since prior snapshot if >=2 snapshots exist and 24h isn't yet available
    since_previous_growth: dict[str, Any] | None = None
    if prev_snapshot is not None:
        p_ts, p_dt, p_rows = prev_snapshot
        p_elapsed = (latest_dt - p_dt).total_seconds() / 3600.0
        since_previous_growth = compute_growth_for_snapshot(
            latest_rows, p_rows, p_elapsed, p_ts, f"Since Prior Snapshot ({p_elapsed:.1f}h)"
        )

    # Changes since prior snapshot
    changes = compute_changes_since_previous(
        latest_rows, prev_snapshot[2] if prev_snapshot is not None else None
    )
    changed_premiere_ids = {c["mal_id"] for c in changes["premiere_changes"]}

    # Premiere week breakdown (eligible shows)
    premiere_breakdown: dict[str, list[dict[str, Any]]] = {bucket: [] for bucket in PREMIERE_BUCKETS}
    for row in eligible_shows:
        bucket = row["fal_premiere_week"] if row["fal_premiere_week"] in premiere_breakdown else "TBA"
        premiere_breakdown[bucket].append(
            {
                "mal_id": row["mal_id"],
                "title": row["title"],
                "aired_from": row["aired_from"] or "TBA",
                "plan_to_watch": row["plan_to_watch"],
                "favorites": row["favorites"],
                "episodes": row["episodes"],
                "is_sequel": row["is_sequel"],
                "studios": row["studios"],
                "premiere_changed": row["mal_id"] in changed_premiere_ids,
            }
        )

    # Unknown episode count watchlist (eligible shows with null episodes)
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

    return {
        "metadata": {
            "season": "Winter 2027",
            "latest_timestamp_utc": latest_ts,
            "earliest_timestamp_utc": earliest_ts,
            "total_snapshots": len(snapshots),
            "history_span_hours": round(span_hours, 2),
            "history_span_days": round(span_hours / 24.0, 2),
            "total_tracked_entries": len(all_latest_sorted),
            "eligible_count": len(eligible_shows),
            "borderline_count": len(borderline_shows),
            "blacklisted_count": len(blacklisted_shows),
            "other_ineligible_count": ineligible_other_count,
            "unknown_episodes_eligible_count": len(unknown_episodes_all),
            "fal_milestones_utc": {
                "registration_opens": FAL_REG_OPEN_UTC.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "registration_closes": FAL_REG_CLOSE_UTC.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "week_1_cutoff": FAL_WEEK1_CUTOFF_UTC.strftime("%Y-%m-%dT%H:%M:%SZ"),
                "ace_threshold": FAL_ACE_THRESHOLD,
            },
            "days_until_registration_close": round((FAL_REG_CLOSE_UTC - latest_dt).total_seconds() / 86400.0, 2),
        },
        "leaderboard_eligible": eligible_shows,
        "borderline_shows": borderline_shows,
        "blacklisted_shows": blacklisted_shows,
        "growth_windows": growth_windows,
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


def render_growth_section(lines: list[str], key: str, block: dict[str, Any]) -> None:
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

    # PTW Absolute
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

    # PTW Percentage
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

    # Favorites Absolute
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

    # Favorites Percentage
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
    lines: list[str] = []

    lines.append("# Winter 2027 FAL — Latest MAL Pre-Season Summary")
    lines.append("")
    lines.append("## Snapshot Overview")
    lines.append(f"- **Latest Snapshot (UTC):** `{meta['latest_timestamp_utc']}`")
    lines.append(f"- **Total Snapshots Collected:** `{meta['total_snapshots']}`")
    lines.append(
        f"- **Date Range Covered:** `{meta['earliest_timestamp_utc']}` → `{meta['latest_timestamp_utc']}` "
        f"(`{meta['history_span_days']:.2f}` days / `{meta['history_span_hours']:.1f}` hours)"
    )
    lines.append(
        f"- **Tracked Winter 2027 Entries:** `{meta['total_tracked_entries']}` total "
        f"(`{meta['eligible_count']}` eligible, `{meta['borderline_count']}` borderline/verify, "
        f"`{meta['blacklisted_count']}` explicitly blacklisted, `{meta['other_ineligible_count']}` other ineligible)"
    )
    lines.append(
        f"- **Key Winter 2027 FAL Milestones:** Registration opens `{meta['fal_milestones_utc']['registration_opens']}`, "
        f"closes **`{meta['fal_milestones_utc']['registration_closes']}`** "
        f"(`{meta['days_until_registration_close']:.1f}` days left), "
        f"Week 1 cutoff `{meta['fal_milestones_utc']['week_1_cutoff']}`, "
        f"Ace Cap = **`{meta['fal_milestones_utc']['ace_threshold']:,}`** Watching+Completed."
    )
    lines.append("")

    # 1. Leaderboard (Eligible Shows)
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
        title_cell = f"[{esc(r['title'])}]({r['mal_url']}) (`{r['mal_id']}`)" if r["mal_url"] else f"{esc(r['title'])} (`{r['mal_id']}`)"
        if r["eligibility_note"] != "Eligible":
            title_cell += f" _[{esc(r['eligibility_note'])}]_"
        lines.append(
            f"| {idx} | {title_cell} | {fmt_int(r['plan_to_watch'])} | {fmt_int(r['members'])} | "
            f"{fmt_int(r['favorites'])} | {fmt_ratio_pct(r['fav_to_ptw_ratio'])} | "
            f"{'Yes' if r['is_sequel'] else 'No'} | {eps_str} | {aired_str} | "
            f"{esc(r['fal_premiere_week'])} | {esc(r['studios'] or 'TBA')} | {esc(r['source'] or 'Unknown')} |"
        )
    lines.append("")

    # Borderline & Blacklisted reference tables
    if summary["borderline_shows"]:
        lines.append("### Borderline Shows — Verify on Official FAL Registration Page")
        lines.append("_Winter 2027 rules allow select ONAs; verify whether any high-PTW entries below appear on the Dec 14 registration page._")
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
        lines.append("### Explicitly Blacklisted Winter 2027 Shows (Ineligible per FAL Rules)")
        for r in summary["blacklisted_shows"]:
            lines.append(
                f"- **{esc(r['title'])}** (`{r['mal_id']}`) — Members: `{fmt_int(r['members'])}`, "
                f"Favs: `{fmt_int(r['favorites'])}`, Aired: `{r['aired_from'] or 'TBA'}`"
            )
        lines.append("")

    # 2. Growth Velocity Tables
    lines.append("## 2. Growth Velocity Tables (Eligible Shows)")
    lines.append("_Legend: 🔥 = annualized weekly pace >= 5,000 PTW/wk (breakout trigger); ⭐ = >= 2,000 PTW/wk (watchlist trigger)._")
    lines.append("")
    for key, _, _, _, _ in GROWTH_WINDOWS:
        render_growth_section(lines, key, summary["growth_windows"][key])

    if (
        not summary["growth_windows"]["24h"]["available"]
        and summary["since_previous_growth"] is not None
    ):
        render_growth_section(lines, "previous", summary["since_previous_growth"])

    # 3. Premiere Week Breakdown
    lines.append("## 3. Premiere Week Breakdown (Eligible Shows)")
    lines.append(
        "_Boundaries from `docs/winter_2027_rules.md`: **Week 1** `<= 2027-01-10`, **Week 2** `2027-01-11` to `2027-01-17`, "
        "**Week 3+** `>= 2027-01-18` (after `2027-02-07` = Week 5 DQ risk), **TBA** = exact day unconfirmed._"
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
                lines.append(f"### Removed from Winter 2027 Listing ({len(changes['removed_entries'])})")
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


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build Winter 2027 FAL summary Markdown and JSON.")
    parser.add_argument(
        "--input",
        type=Path,
        default=HISTORY_CSV_PATH,
        help="Path to history CSV file (default: data/winter_2027_history.csv)",
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=SUMMARY_MD_PATH,
        help="Path to output Markdown summary (default: data/latest_summary.md)",
    )
    parser.add_argument(
        "--output-json",
        type=Path,
        default=SUMMARY_JSON_PATH,
        help="Path to output JSON summary (default: data/latest_summary.json)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    snapshots = load_snapshots(args.input)
    summary = build_summary_data(snapshots)

    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)

    args.output_json.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    args.output_md.write_text(render_markdown(summary), encoding="utf-8")

    print(
        f"Generated {args.output_md} and {args.output_json} "
        f"(snapshots={summary['metadata']['total_snapshots']}, "
        f"eligible={summary['metadata']['eligible_count']})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

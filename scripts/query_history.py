#!/usr/bin/env python3
"""Query longitudinal growth across arbitrary dates or anime trajectories in data/<season>/history.csv.

Examples:
  # List all stored snapshot timestamps for Winter 2027
  python scripts/query_history.py --season winter_2027 --list-snapshots

  # Show top PTW risers over the last 5 days (once >=5 days of history exist)
  python scripts/query_history.py --season winter_2027 --days-ago 5

  # Show growth between two arbitrary dates (works for longitudinal studies)
  python scripts/query_history.py --season winter_2027 --from 2026-12-14 --to 2026-12-21

  # Reconstruct 5-day growth as it looked on a past date
  python scripts/query_history.py --season winter_2027 --as-of 2026-12-25 --days-ago 5

  # Inspect one anime's full historical growth curve
  python scripts/query_history.py --season winter_2027 --mal-id 56732
  python scripts/query_history.py --season winter_2027 --search "Frieren"
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from build_summary import esc, fmt_int, fmt_signed_int, fmt_signed_pct, load_snapshots  # noqa: E402
from season_config import CONFIG_PATH, resolve_season_config  # noqa: E402


def is_date_only(value: str) -> bool:
    cleaned = value.strip()
    return len(cleaned) == 10 and cleaned[4] == "-" and cleaned[7] == "-"


def parse_target_dt(value: str, end_of_day: bool = False) -> datetime:
    cleaned = value.strip()
    if is_date_only(cleaned):
        dt = datetime.strptime(cleaned, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        if end_of_day:
            dt = dt + timedelta(hours=23, minutes=59, seconds=59)
        return dt
    return datetime.fromisoformat(cleaned.replace("Z", "+00:00")).astimezone(timezone.utc)


def select_nearest_snapshot(
    snapshots: list[tuple[str, datetime, dict[int, dict[str, Any]]]],
    target_dt: datetime,
) -> tuple[str, datetime, dict[int, dict[str, Any]]]:
    return min(snapshots, key=lambda snap: abs((snap[1] - target_dt).total_seconds()))


def select_snapshot_for_bound(
    snapshots: list[tuple[str, datetime, dict[int, dict[str, Any]]]],
    value: str,
    bound: str,
) -> tuple[str, datetime, dict[int, dict[str, Any]]]:
    """Select snapshot for a --from ('start') or --to/--as-of ('end') date or timestamp."""
    cleaned = value.strip()
    if is_date_only(cleaned):
        same_day = [s for s in snapshots if s[1].strftime("%Y-%m-%d") == cleaned]
        if same_day:
            return same_day[0] if bound == "start" else same_day[-1]
        if bound == "start":
            target = parse_target_dt(cleaned, end_of_day=False)
            after = [s for s in snapshots if s[1] >= target]
            return after[0] if after else snapshots[-1]
        target = parse_target_dt(cleaned, end_of_day=True)
        before = [s for s in snapshots if s[1] <= target]
        return before[-1] if before else snapshots[0]
    return select_nearest_snapshot(snapshots, parse_target_dt(cleaned, end_of_day=(bound == "end")))


def query_growth_range(
    snapshots: list[tuple[str, datetime, dict[int, dict[str, Any]]]],
    start_snap: tuple[str, datetime, dict[int, dict[str, Any]]],
    end_snap: tuple[str, datetime, dict[int, dict[str, Any]]],
    include_ineligible: bool = False,
    sort_by: str = "ptw_abs",
    min_base_ptw: int = 0,
    limit: int = 25,
) -> dict[str, Any]:
    start_ts, start_dt, start_rows = start_snap
    end_ts, end_dt, end_rows = end_snap
    elapsed_hours = (end_dt - start_dt).total_seconds() / 3600.0

    results: list[dict[str, Any]] = []
    for mal_id, cur in end_rows.items():
        if not include_ineligible and not cur["fal_eligible"]:
            continue
        prev = start_rows.get(mal_id)
        if prev is None:
            continue

        cur_ptw = cur["plan_to_watch"]
        prev_ptw = prev["plan_to_watch"]
        ptw_abs = (cur_ptw - prev_ptw) if (cur_ptw is not None and prev_ptw is not None) else None
        ptw_pct = round((ptw_abs / prev_ptw) * 100.0, 2) if (ptw_abs is not None and prev_ptw and prev_ptw > 0) else None

        cur_fav = cur["favorites"]
        prev_fav = prev["favorites"]
        fav_abs = (cur_fav - prev_fav) if (cur_fav is not None and prev_fav is not None) else None
        fav_pct = round((fav_abs / prev_fav) * 100.0, 2) if (fav_abs is not None and prev_fav and prev_fav > 0) else None

        if min_base_ptw > 0 and (prev_ptw is None or prev_ptw < min_base_ptw):
            continue

        results.append(
            {
                "mal_id": mal_id,
                "title": cur["title"],
                "fal_eligible": cur["fal_eligible"],
                "is_sequel": cur["is_sequel"],
                "fal_premiere_week": cur["fal_premiere_week"],
                "aired_from": cur["aired_from"] or "TBA",
                "episodes": cur["episodes"],
                "start_ptw": prev_ptw,
                "end_ptw": cur_ptw,
                "ptw_delta_abs": ptw_abs,
                "ptw_delta_pct": ptw_pct,
                "start_favorites": prev_fav,
                "end_favorites": cur_fav,
                "fav_delta_abs": fav_abs,
                "fav_delta_pct": fav_pct,
                "start_members": prev["members"],
                "end_members": cur["members"],
            }
        )

    sort_keys = {
        "ptw_abs": lambda r: (r["ptw_delta_abs"] if r["ptw_delta_abs"] is not None else -10**12, r["end_ptw"] or -1),
        "ptw_pct": lambda r: (r["ptw_delta_pct"] if r["ptw_delta_pct"] is not None else -10**12, r["ptw_delta_abs"] or -1),
        "fav_abs": lambda r: (r["fav_delta_abs"] if r["fav_delta_abs"] is not None else -10**12, r["end_favorites"] or -1),
        "fav_pct": lambda r: (r["fav_delta_pct"] if r["fav_delta_pct"] is not None else -10**12, r["fav_delta_abs"] or -1),
        "ptw": lambda r: (r["end_ptw"] if r["end_ptw"] is not None else -1, r["end_members"] or -1),
    }
    results.sort(key=sort_keys[sort_by], reverse=True)
    if limit > 0:
        results = results[:limit]

    return {
        "start_timestamp_utc": start_ts,
        "end_timestamp_utc": end_ts,
        "elapsed_hours": round(elapsed_hours, 2),
        "elapsed_days": round(elapsed_hours / 24.0, 2),
        "sort_by": sort_by,
        "rows": results,
    }


def query_anime_trajectory(
    snapshots: list[tuple[str, datetime, dict[int, dict[str, Any]]]],
    mal_id: int | None = None,
    search: str | None = None,
) -> dict[str, Any]:
    target_id = mal_id
    if target_id is None and search:
        needle = search.lower()
        # Match against latest snapshot first, then all snapshots
        for _, _, rows in reversed(snapshots):
            for mid, row in rows.items():
                if needle in row["title"].lower() or needle in row["title_english"].lower():
                    target_id = mid
                    break
            if target_id is not None:
                break

    if target_id is None:
        raise ValueError(f"No matching anime found for search='{search}'.")

    points: list[dict[str, Any]] = []
    first_ptw: int | None = None
    first_fav: int | None = None
    prev_ptw: int | None = None
    prev_fav: int | None = None
    title = ""

    for ts, _, rows in snapshots:
        row = rows.get(target_id)
        if row is None:
            continue
        title = row["title"]
        ptw = row["plan_to_watch"]
        fav = row["favorites"]
        if first_ptw is None and ptw is not None:
            first_ptw = ptw
        if first_fav is None and fav is not None:
            first_fav = fav

        points.append(
            {
                "timestamp_utc": ts,
                "plan_to_watch": ptw,
                "ptw_step_delta": (ptw - prev_ptw) if (ptw is not None and prev_ptw is not None) else None,
                "ptw_cum_delta": (ptw - first_ptw) if (ptw is not None and first_ptw is not None) else None,
                "favorites": fav,
                "fav_step_delta": (fav - prev_fav) if (fav is not None and prev_fav is not None) else None,
                "fav_cum_delta": (fav - first_fav) if (fav is not None and first_fav is not None) else None,
                "members": row["members"],
                "watching": row["watching"],
                "completed": row["completed"],
                "dropped": row["dropped"],
                "score": row["score"],
                "episodes": row["episodes"],
                "aired_from": row["aired_from"] or "TBA",
                "fal_premiere_week": row["fal_premiere_week"],
            }
        )
        if ptw is not None:
            prev_ptw = ptw
        if fav is not None:
            prev_fav = fav

    if not points:
        raise ValueError(f"MAL ID {target_id} not found in history.")

    return {"mal_id": target_id, "title": title, "points": points}


def format_growth_markdown(season_slug: str, data: dict[str, Any]) -> str:
    lines = [
        f"## Longitudinal Growth Query — `{season_slug}`",
        f"- **Range:** `{data['start_timestamp_utc']}` → `{data['end_timestamp_utc']}` (`{data['elapsed_days']:.2f}` days / `{data['elapsed_hours']:.1f}` hours)",
        f"- **Sorted By:** `{data['sort_by']}`",
        "",
        "| # | Title (MAL ID) | Start PTW | End PTW | Δ PTW | Δ PTW % | End Favs | Δ Favs | Δ Fav % | FAL Week |",
        "| :---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |",
    ]
    for idx, r in enumerate(data["rows"], start=1):
        lines.append(
            f"| {idx} | {esc(r['title'])} (`{r['mal_id']}`) | {fmt_int(r['start_ptw'])} | {fmt_int(r['end_ptw'])} | "
            f"{fmt_signed_int(r['ptw_delta_abs'])} | {fmt_signed_pct(r['ptw_delta_pct'])} | "
            f"{fmt_int(r['end_favorites'])} | {fmt_signed_int(r['fav_delta_abs'])} | "
            f"{fmt_signed_pct(r['fav_delta_pct'])} | {esc(r['fal_premiere_week'])} |"
        )
    return "\n".join(lines)


def format_trajectory_markdown(season_slug: str, data: dict[str, Any]) -> str:
    lines = [
        f"## Trajectory — {esc(data['title'])} (`{data['mal_id']}`, `{season_slug}`)",
        "",
        "| Timestamp (UTC) | PTW | Step Δ | Cum Δ | Favs | Step Δ | Cum Δ | Watching | Dropped | Score | Eps | Aired |",
        "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: | :---: |",
    ]
    for p in data["points"]:
        score_str = f"{p['score']:.2f}" if p["score"] is not None else "—"
        eps_str = str(p["episodes"]) if p["episodes"] is not None else "?"
        lines.append(
            f"| `{p['timestamp_utc']}` | {fmt_int(p['plan_to_watch'])} | {fmt_signed_int(p['ptw_step_delta'])} | "
            f"{fmt_signed_int(p['ptw_cum_delta'])} | {fmt_int(p['favorites'])} | "
            f"{fmt_signed_int(p['fav_step_delta'])} | {fmt_signed_int(p['fav_cum_delta'])} | "
            f"{fmt_int(p['watching'])} | {fmt_int(p['dropped'])} | {score_str} | {eps_str} | {esc(p['aired_from'])} |"
        )
    return "\n".join(lines)


def format_csv_rows(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return ""
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().rstrip("\n")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Query longitudinal MAL stats history across arbitrary dates.")
    parser.add_argument("--season", type=str, default=None, help="Season slug, e.g. 'winter_2027' or 'summer_2027'")
    parser.add_argument("--input", type=Path, default=None, help="Optional explicit path to history.csv")
    parser.add_argument("--shows-input", type=Path, default=None, help="Optional explicit path to shows.csv")
    parser.add_argument("--list-snapshots", action="store_true", help="List all stored snapshot timestamps")
    parser.add_argument("--days-ago", type=float, default=None, help="Compare --as-of snapshot against N days earlier")
    parser.add_argument("--from", dest="from_date", type=str, default=None, help="Start date/timestamp (YYYY-MM-DD or ISO UTC)")
    parser.add_argument("--to", dest="to_date", type=str, default=None, help="End date/timestamp (YYYY-MM-DD or ISO UTC)")
    parser.add_argument("--as-of", type=str, default=None, help="Anchor end date/timestamp (default: latest snapshot)")
    parser.add_argument("--mal-id", type=int, default=None, help="Inspect full historical trajectory for one MAL ID")
    parser.add_argument("--search", type=str, default=None, help="Inspect full historical trajectory matching title substring")
    parser.add_argument(
        "--sort",
        choices=["ptw_abs", "ptw_pct", "fav_abs", "fav_pct", "ptw"],
        default="ptw_abs",
        help="Sort order for range queries (default: ptw_abs)",
    )
    parser.add_argument("--min-base-ptw", type=int, default=0, help="Filter minimum starting PTW for range queries")
    parser.add_argument("--limit", type=int, default=25, help="Max rows to display (0 = unlimited)")
    parser.add_argument("--include-ineligible", action="store_true", help="Include ineligible/borderline shows")
    parser.add_argument("--format", choices=["markdown", "json", "csv"], default="markdown", help="Output format")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    season_cfg = resolve_season_config(args.season, config_path=CONFIG_PATH)
    csv_path = args.input or season_cfg.history_csv
    shows_path = args.shows_input or (csv_path.parent / "shows.csv" if args.input else season_cfg.shows_csv)
    snapshots = load_snapshots(csv_path, shows_path=shows_path)

    if args.list_snapshots:
        items = [
            {
                "index": idx,
                "timestamp_utc": ts,
                "total_rows": len(rows),
                "eligible_rows": sum(1 for r in rows.values() if r["fal_eligible"]),
            }
            for idx, (ts, _, rows) in enumerate(snapshots, start=1)
        ]
        if args.format == "json":
            print(json.dumps(items, indent=2))
        elif args.format == "csv":
            print(format_csv_rows(items))
        else:
            print(f"## Stored Snapshots — `{season_cfg.slug}` ({len(items)} total)\n")
            print("| # | Timestamp (UTC) | Total Rows | Eligible Rows |")
            print("| :---: | :--- | ---: | ---: |")
            for it in items:
                print(f"| {it['index']} | `{it['timestamp_utc']}` | {it['total_rows']} | {it['eligible_rows']} |")
        return 0

    if args.mal_id is not None or args.search:
        traj = query_anime_trajectory(snapshots, mal_id=args.mal_id, search=args.search)
        if args.format == "json":
            print(json.dumps(traj, indent=2, ensure_ascii=False))
        elif args.format == "csv":
            print(format_csv_rows(traj["points"]))
        else:
            print(format_trajectory_markdown(season_cfg.slug, traj))
        return 0

    if len(snapshots) < 2:
        print(
            f"Only {len(snapshots)} snapshot stored in {csv_path}; collect at least 2 snapshots before running range growth queries.",
            file=sys.stderr,
        )
        return 1

    if args.to_date:
        end_snap = select_snapshot_for_bound(snapshots, args.to_date, bound="end")
    elif args.as_of:
        end_snap = select_snapshot_for_bound(snapshots, args.as_of, bound="end")
    else:
        end_snap = snapshots[-1]

    if args.from_date:
        start_snap = select_snapshot_for_bound(snapshots, args.from_date, bound="start")
    elif args.days_ago is not None:
        target_start = end_snap[1] - timedelta(days=args.days_ago)
        earliest_dt = snapshots[0][1]
        if target_start < earliest_dt - timedelta(hours=12):
            avail_days = (end_snap[1] - earliest_dt).total_seconds() / 86400.0
            print(
                f"Note: Requested {args.days_ago} days before {end_snap[0]}, but earliest stored snapshot is "
                f"{snapshots[0][0]} ({avail_days:.2f} days span). Using earliest available snapshot.",
                file=sys.stderr,
            )
        start_snap = select_nearest_snapshot(snapshots, target_start)
    else:
        # Default: full cumulative span from first snapshot to end_snap
        start_snap = snapshots[0]

    data = query_growth_range(
        snapshots=snapshots,
        start_snap=start_snap,
        end_snap=end_snap,
        include_ineligible=args.include_ineligible,
        sort_by=args.sort,
        min_base_ptw=args.min_base_ptw,
        limit=args.limit,
    )

    if args.format == "json":
        print(json.dumps(data, indent=2, ensure_ascii=False))
    elif args.format == "csv":
        print(format_csv_rows(data["rows"]))
    else:
        print(format_growth_markdown(season_cfg.slug, data))
    return 0


if __name__ == "__main__":
    sys.exit(main())

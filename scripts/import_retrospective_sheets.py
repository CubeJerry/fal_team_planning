#!/usr/bin/env python3
"""Import historical FAL / FakeFAL Google Sheets (.xlsx exports) into normalized data/<season>/ databases.

Handles all four historical spreadsheet schema generations (Fall 2022 through Fall 2026):
  - Family A: fall_2022 ('Anime' tab, 7-col weekly blocks)
  - Family B: winter_2023 ('Weekly Stats' tab, 10-col weekly blocks with Refresh Time)
  - Family C: spring_2023 ('W.Stats' tab, 6-col weekly blocks + 'Stats' final status)
  - Family D: summer_2023 .. fall_2026 ('Stats' tab, 10-col weekly blocks from Week -4..13 + 'Info' + 'Air' + 'Pts')

Writes normalized, schema-compatible files per season under data/<season_slug>/:
  - shows.csv       (exact SHOWS_COLUMNS matching live Tenrai/Jikan pipeline)
  - history.csv     (exact HISTORY_COLUMNS matching live Tenrai/Jikan pipeline)
  - fal_weekly.csv  (weekly FAL snapshot with week index, status, discussion, and FAL points when available)
  - season_meta.json (source Google Sheet URL, FAL vs FakeFAL, participants, ace threshold, multipliers)

Then scripts/build_summary.py generates daily_growth.csv, latest_summary.md, latest_summary.json,
and updates data/index.json across all live + retrospective seasons.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from fetch_mal_stats import (  # noqa: E402
    HISTORY_COLUMNS,
    SHOWS_COLUMNS,
    infer_is_sequel_from_titles,
)
from season_config import (  # noqa: E402
    DATA_ROOT,
    SeasonConfig,
    parse_utc,
    resolve_season_config,
)

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
REL_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
PKG_NS = {"p": "http://schemas.openxmlformats.org/package/2006/relationships"}

FAL_WEEKLY_COLUMNS = [
    "fal_week",
    "timestamp_utc",
    "mal_id",
    "title",
    "fal_eligible",
    "status",
    "score",
    "watching",
    "completed",
    "dropped",
    "favorites",
    "plan_to_watch",
    "discussion",
    "all_discussion",
    "pts_total",
    "pts_watching",
    "pts_discussion",
    "pts_score",
    "pts_dropped",
    "pts_favorites",
]

# Catalog from YuukiTheFlash's MAL blog (https://myanimelist.net/blog.php?eid=909159)
# plus verified Fall 2025 Google Drive sheet ID.
HISTORICAL_CATALOG: dict[str, dict[str, Any]] = {
    "fall_2022": {
        "sheet_id": "1byM23d29CQ01AyiLdnHERVdsIfywLcNtvLQ4l0-gdPY",
        "is_fakefal": False,
        "participants": 39086,
        "season_status": "ended",
        "fallback_start_utc": "2022-10-02T22:00:00Z",
        "fallback_end_utc": "2023-01-01T22:00:00Z",
        "fallback_ace_threshold": 85000,
    },
    "winter_2023": {
        "sheet_id": "13jNW6JUUPZXWEe1mcMq2PI2phpA30QghbAja5DqmST4",
        "is_fakefal": True,
        "participants": 18,
        "season_status": "ended",
        "fallback_start_utc": "2023-01-01T22:00:00Z",
        "fallback_end_utc": "2023-04-02T22:00:00Z",
        "fallback_ace_threshold": 85000,
    },
    "spring_2023": {
        "sheet_id": "1IZLV76cprLsLfld3EgabO0zL-40MUAG3TOPMIctv0cM",
        "is_fakefal": False,
        "participants": 35865,
        "season_status": "ended",
        "fallback_start_utc": "2023-04-02T22:00:00Z",
        "fallback_end_utc": "2023-07-02T22:00:00Z",
        "fallback_ace_threshold": 80000,
    },
    "summer_2023": {
        "sheet_id": "1lB6c0gb1Hex8l6FIGc7mEV25f0OE9zdiRBskOaH4yGQ",
        "is_fakefal": False,
        "participants": 30172,
        "season_status": "ended",
        "fallback_start_utc": "2023-07-02T22:00:00Z",
        "fallback_end_utc": "2023-10-01T22:00:00Z",
        "fallback_ace_threshold": 75000,
    },
    "fall_2023": {
        "sheet_id": "1b-KWJ3lVftbU0dwK6QJEFZfe9n0rcntl5z4-YqPBp0U",
        "is_fakefal": False,
        "participants": 24136,
        "season_status": "ended",
        "fallback_start_utc": "2023-10-01T22:00:00Z",
        "fallback_end_utc": "2023-12-31T22:00:00Z",
        "fallback_ace_threshold": 80000,
    },
    "winter_2024": {
        "sheet_id": "1dfqI8Yu2n7ld5se9flprRclNnCObvowy4XInXR-QHHc",
        "is_fakefal": False,
        "participants": 23628,
        "season_status": "ended",
        "fallback_start_utc": "2023-12-31T22:00:00Z",
        "fallback_end_utc": "2024-03-31T22:00:00Z",
        "fallback_ace_threshold": 65000,
    },
    "spring_2024": {
        "sheet_id": "1zWmGswnjLzFlLQhnihjg1LFloayqJOr1WG6gv2WvFUE",
        "is_fakefal": False,
        "participants": 27278,
        "season_status": "ended",
        "fallback_start_utc": "2024-03-31T22:00:00Z",
        "fallback_end_utc": "2024-06-30T22:00:00Z",
        "fallback_ace_threshold": 70000,
    },
    "summer_2024": {
        "sheet_id": "1MqgEH8dc84JSXG70Ar9G1gU4m9lCnnq-Ii1V1yRgU1k",
        "is_fakefal": True,
        "participants": 73,
        "season_status": "ended",
        "fallback_start_utc": "2024-06-30T22:00:00Z",
        "fallback_end_utc": "2024-09-29T22:00:00Z",
        "fallback_ace_threshold": 60000,
    },
    "fall_2024": {
        "sheet_id": "1jwlTpSG3MRZnDgEqXo-B_PwWgabXSnlZqgdNQh0abCQ",
        "is_fakefal": False,
        "participants": 27020,
        "season_status": "ended",
        "fallback_start_utc": "2024-09-29T22:00:00Z",
        "fallback_end_utc": "2024-12-29T22:00:00Z",
        "fallback_ace_threshold": 70000,
    },
    "winter_2025": {
        "sheet_id": "1yFFjCx62Wg9aUXyOQMDs1aSOb8HBwU1vlwUY8lBmSE0",
        "is_fakefal": True,
        "participants": 57,
        "season_status": "ended",
        "fallback_start_utc": "2024-12-29T22:00:00Z",
        "fallback_end_utc": "2025-03-30T22:00:00Z",
        "fallback_ace_threshold": 55000,
    },
    "spring_2025": {
        "sheet_id": "1OPC04qrvHsLJH9AXW0xC8PXw9BdNBIpgxl1yl6RabK8",
        "is_fakefal": False,
        "participants": 23440,
        "season_status": "ended",
        "fallback_start_utc": "2025-03-30T22:00:00Z",
        "fallback_end_utc": "2025-06-29T22:00:00Z",
        "fallback_ace_threshold": 55000,
    },
    "summer_2025": {
        "sheet_id": "1mpLsKGbGg6dRJvZrXkBlMc0d6JeYicW42xjIo-4vAto",
        "is_fakefal": False,
        "participants": 21290,
        "season_status": "ended",
        "fallback_start_utc": "2025-06-29T22:00:00Z",
        "fallback_end_utc": "2025-09-28T22:00:00Z",
        "fallback_ace_threshold": 70000,
    },
    "fall_2025": {
        "sheet_id": "1uGxnqlZM2LS-Vec0__YwGdHDWcV9TZ6BskAGwB9JMYw",
        "is_fakefal": False,
        "participants": 18537,
        "season_status": "ended",
        "fallback_start_utc": "2025-09-28T22:00:00Z",
        "fallback_end_utc": "2025-12-28T22:00:00Z",
        "fallback_ace_threshold": 60000,
    },
    "winter_2026": {
        "sheet_id": "18-kYRFaghDM37EmVXYVzjCD0JKfIaN5qrnCmjFeRrI0",
        "is_fakefal": True,
        "participants": 38,
        "season_status": "ended",
        "fallback_start_utc": "2025-12-28T22:00:00Z",
        "fallback_end_utc": "2026-03-29T22:00:00Z",
        "fallback_ace_threshold": 45000,
    },
    "spring_2026": {
        "sheet_id": "15cNJ4fdZtrfkhj33zDJTI5R7I1YeB55by5xgGtuCZ7s",
        "is_fakefal": False,
        "participants": 18727,
        "season_status": "ended",
        "fallback_start_utc": "2026-03-29T22:00:00Z",
        "fallback_end_utc": "2026-06-28T22:00:00Z",
        "fallback_ace_threshold": 60000,
    },
    "summer_2026": {
        "sheet_id": "1qyQ8Akk84m5XsFHi9BrVIcFCnx1bZkNy-cpPS1oqctU",
        "is_fakefal": True,
        "participants": 40,
        "season_status": "ended",
        "fallback_start_utc": "2026-06-28T22:00:00Z",
        "fallback_end_utc": "2026-09-27T22:00:00Z",
        "fallback_ace_threshold": 50000,
    },
    "fall_2026": {
        "sheet_id": "1UIWjO1Yr-sGsh3rxnEiUyW-dQP_rsnA-_c6b6c4mx4k",
        "is_fakefal": False,
        "participants": 17025,
        "season_status": "ongoing",
        "fallback_start_utc": "2026-09-27T22:00:00Z",
        "fallback_end_utc": "2026-12-27T22:00:00Z",
        "fallback_ace_threshold": 50000,
    },
}


def col_to_idx(col_letters: str) -> int:
    n = 0
    for ch in col_letters:
        n = n * 26 + (ord(ch.upper()) - ord("A") + 1)
    return n - 1


def excel_serial_to_dt(val: Any) -> datetime | None:
    if val is None:
        return None
    s = str(val).strip()
    if not s:
        return None
    try:
        f = float(s)
        if f < 40000 or f > 55000:
            return None
        return datetime(1899, 12, 30, tzinfo=timezone.utc) + timedelta(days=f)
    except ValueError:
        return None


def dt_to_iso_minute(dt: datetime) -> str:
    # Round to nearest minute for clean canonical weekly snapshot timestamps
    rounded = dt.replace(second=0, microsecond=0)
    if dt.second >= 30:
        rounded += timedelta(minutes=1)
    return rounded.strftime("%Y-%m-%dT%H:%M:%SZ")


def to_int(val: Any) -> int | None:
    if val is None:
        return None
    s = str(val).strip().replace(",", "")
    if not s or s.startswith("#") or s in {"-", "N/A", "NYA", "None", "null"}:
        return None
    try:
        return int(round(float(s)))
    except ValueError:
        return None


def to_float(val: Any) -> float | None:
    if val is None:
        return None
    s = str(val).strip().replace(",", "")
    if not s or s.startswith("#") or s in {"-", "N/A", "NYA", "None", "null"}:
        return None
    try:
        return float(s)
    except ValueError:
        return None


class XlsxReader:
    """Zero-dependency streaming XLSX workbook reader."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self._zf = zipfile.ZipFile(path)
        self.shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in self._zf.namelist():
            root = ET.fromstring(self._zf.read("xl/sharedStrings.xml"))
            for si in root.findall("m:si", NS):
                self.shared_strings.append("".join(t.text or "" for t in si.findall(".//m:t", NS)))

        wb = ET.fromstring(self._zf.read("xl/workbook.xml"))
        rels = ET.fromstring(self._zf.read("xl/_rels/workbook.xml.rels"))
        rid_to_target = {r.attrib["Id"]: r.attrib["Target"] for r in rels.findall("p:Relationship", PKG_NS)}
        self.sheet_paths: dict[str, str] = {}
        for s in wb.findall(".//m:sheets/m:sheet", NS):
            name = s.attrib["name"]
            tgt = rid_to_target[s.attrib[REL_NS]]
            self.sheet_paths[name] = tgt if tgt.startswith("xl/") else f"xl/{tgt.lstrip('/')}"

    def close(self) -> None:
        self._zf.close()

    def __enter__(self) -> "XlsxReader":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()

    def find_tab(self, candidates: list[str]) -> str | None:
        for cand in candidates:
            for name in self.sheet_paths:
                if name.strip().lower() == cand.lower():
                    return name
        return None

    def read_tab(self, tab_name: str, max_rows: int | None = None) -> list[list[str]]:
        path = self.sheet_paths[tab_name]
        rows: list[list[str]] = []
        with self._zf.open(path) as sf:
            for _, elem in ET.iterparse(sf, events=("end",)):
                if elem.tag == f"{{{NS['m']}}}row":
                    row_vals: dict[int, str] = {}
                    for c in elem.findall("m:c", NS):
                        m = re.match(r"([A-Z]+)", c.attrib.get("r", ""))
                        if not m:
                            continue
                        ci = col_to_idx(m.group(1))
                        ctype = c.attrib.get("t")
                        v_el = c.find("m:v", NS)
                        is_el = c.find("m:is", NS)
                        val = ""
                        if ctype == "s" and v_el is not None and v_el.text:
                            val = self.shared_strings[int(v_el.text)]
                        elif ctype == "inlineStr" and is_el is not None:
                            val = "".join(t.text or "" for t in is_el.findall(".//m:t", NS))
                        elif v_el is not None and v_el.text:
                            val = v_el.text
                        row_vals[ci] = val
                    if row_vals:
                        mc = max(row_vals.keys())
                        rows.append([row_vals.get(i, "") for i in range(mc + 1)])
                    else:
                        rows.append([])
                    elem.clear()
                    if max_rows and len(rows) >= max_rows:
                        break
        return rows


def cell(row: list[str], idx: int) -> str:
    return row[idx].strip() if (0 <= idx < len(row)) else ""


def parse_info_tab(reader: XlsxReader, slug: str, meta_defaults: dict[str, Any]) -> dict[str, Any]:
    info_tab = reader.find_tab(["Info", "Ranking"])
    start_dt: datetime | None = None
    end_dt: datetime | None = None
    ace_threshold: int | None = None
    true_current_week: int | None = None
    last_stats_refresh_dt: datetime | None = None
    status_label: str = meta_defaults["season_status"]
    disqualified: list[str] = []

    if info_tab:
        rows = reader.read_tab(info_tab, max_rows=35)
        for r in rows:
            for i, val in enumerate(r):
                low = str(val).strip().lower()
                if "season start" in low and i + 1 < len(r):
                    dt = excel_serial_to_dt(r[i + 1])
                    if dt:
                        start_dt = dt
                elif "season end" in low and i + 1 < len(r):
                    dt = excel_serial_to_dt(r[i + 1])
                    if dt:
                        end_dt = dt
                elif "ace" in low and "threshold" in low and i + 1 < len(r):
                    t = to_int(r[i + 1])
                    if t:
                        ace_threshold = t
                elif "true current week" in low and i + 1 < len(r):
                    w = to_int(r[i + 1])
                    if w is not None:
                        true_current_week = w
                elif "last stats refresh" in low and i + 1 < len(r):
                    dt = excel_serial_to_dt(r[i + 1])
                    if dt:
                        last_stats_refresh_dt = dt
                elif "(season ended)" in low or "(ended)" in low or low == "ended":
                    status_label = "ended"
                elif "(ongoing)" in low:
                    status_label = "ongoing"
        # Capture blacklisted/disqualified titles listed under "Disqualified Anime:"
        for idx, r in enumerate(rows):
            for col_i, val in enumerate(r):
                if "disqualified anime" in str(val).strip().lower():
                    for sub_r in rows[idx + 1 : idx + 12]:
                        name_a = cell(sub_r, col_i)
                        name_b = cell(sub_r, col_i + 1)
                        # Some sheets put reason in col_i ("too popular") and title in col_i+1
                        if name_a and name_b and name_a.lower() in {"too popular", "delayed", "unaired", "sequel"}:
                            disqualified.append(name_b)
                        elif name_a and not name_a.startswith("http"):
                            disqualified.append(name_a)
                    break

    if start_dt is None:
        start_dt = parse_utc(meta_defaults["fallback_start_utc"])
    if end_dt is None:
        end_dt = parse_utc(meta_defaults["fallback_end_utc"])
    if ace_threshold is None:
        ace_threshold = int(meta_defaults["fallback_ace_threshold"])

    meta = {
        "season_slug": slug,
        "source_type": "retrospective_sheet",
        "source_sheet_id": meta_defaults["sheet_id"],
        "source_sheet_url": f"https://docs.google.com/spreadsheets/d/{meta_defaults['sheet_id']}",
        "is_fakefal": bool(meta_defaults["is_fakefal"]),
        "participants": meta_defaults["participants"],
        "season_status": status_label,
        "season_start_utc": dt_to_iso_minute(start_dt),
        "season_end_utc": dt_to_iso_minute(end_dt),
        "ace_threshold": ace_threshold,
        "disqualified_listed": disqualified,
    }
    if true_current_week is not None:
        meta["true_current_week"] = true_current_week
    if last_stats_refresh_dt is not None:
        meta["last_stats_refresh_utc"] = dt_to_iso_minute(last_stats_refresh_dt)
    return meta


def parse_now_tab(
    reader: XlsxReader,
) -> tuple[int | None, dict[str, dict[str, Any]], dict[str, dict[str, int | None]]]:
    """Parse live current-week stats & points from the optional 'Now ' tab (for ongoing sheets).

    Returns (week_num, stats_by_title_lower, pts_by_title_lower).
    """
    now_tab = reader.find_tab(["Now"])
    if not now_tab:
        return None, {}, {}
    rows = reader.read_tab(now_tab)
    if len(rows) < 3:
        return None, {}, {}

    # Detect week number from row 0 (e.g. "Weekly Ranking (Week 13)")
    now_week: int | None = None
    for v in rows[0][:10]:
        m = re.search(r"week\s*(\d+)", str(v), re.IGNORECASE)
        if m:
            now_week = int(m.group(1))
            break

    # Row 1 holds column headers for the left-hand full table (cols 0..22)
    hdr = [c.strip().lower() for c in rows[1][:24]]
    if "anime" not in hdr or "watching" not in hdr:
        return now_week, {}, {}

    anime_col = hdr.index("anime")
    # Points columns sit before Status; Statistics columns sit from Status onward
    status_col = hdr.index("status") if "status" in hdr else -1
    if status_col < 0:
        return now_week, {}, {}

    def find_col(names: set[str], start: int, end: int) -> int:
        for i in range(start, min(end, len(hdr))):
            if hdr[i] in names:
                return i
        return -1

    pts_tot_col = find_col({"total"}, anime_col + 1, status_col)
    pts_w_col = find_col({"watching"}, anime_col + 1, status_col)
    pts_d_col = find_col({"discussion", "disc."}, anime_col + 1, status_col)
    pts_s_col = find_col({"score"}, anime_col + 1, status_col)
    pts_dr_col = find_col({"dropped"}, anime_col + 1, status_col)
    pts_f_col = find_col({"favorites"}, anime_col + 1, status_col)

    st_end = len(hdr)
    st_score_col = find_col({"score"}, status_col + 1, st_end)
    st_w_col = find_col({"watching"}, status_col + 1, st_end)
    st_dr_col = find_col({"dropped"}, status_col + 1, st_end)
    st_f_col = find_col({"favorites"}, status_col + 1, st_end)
    st_disc_col = find_col({"disc.", "discussion"}, status_col + 1, st_end)
    st_alld_col = find_col({"all disc."}, status_col + 1, st_end)
    st_ptw_col = find_col({"planning"}, status_col + 1, st_end)

    stats_by_title: dict[str, dict[str, Any]] = {}
    pts_by_title: dict[str, dict[str, int | None]] = {}

    for r in rows[2:]:
        title = cell(r, anime_col)
        if not title:
            continue
        tkey = title.lower()
        watching = to_int(cell(r, st_w_col)) if st_w_col >= 0 else None
        score = to_float(cell(r, st_score_col)) if st_score_col >= 0 else None
        if watching is None and score is None:
            continue
        stats_by_title[tkey] = {
            "status": cell(r, status_col),
            "score": score if (score and score > 0) else None,
            "watching": watching,
            "completed": None,
            "dropped": to_int(cell(r, st_dr_col)) if st_dr_col >= 0 else None,
            "favorites": to_int(cell(r, st_f_col)) if st_f_col >= 0 else None,
            "plan_to_watch": to_int(cell(r, st_ptw_col)) if st_ptw_col >= 0 else None,
            "discussion": to_int(cell(r, st_disc_col)) if st_disc_col >= 0 else None,
            "all_discussion": to_int(cell(r, st_alld_col)) if st_alld_col >= 0 else None,
        }
        pts_by_title[tkey] = {
            "pts_total": to_int(cell(r, pts_tot_col)) if pts_tot_col >= 0 else None,
            "pts_watching": to_int(cell(r, pts_w_col)) if pts_w_col >= 0 else None,
            "pts_discussion": to_int(cell(r, pts_d_col)) if pts_d_col >= 0 else None,
            "pts_score": to_int(cell(r, pts_s_col)) if pts_s_col >= 0 else None,
            "pts_dropped": to_int(cell(r, pts_dr_col)) if pts_dr_col >= 0 else None,
            "pts_favorites": to_int(cell(r, pts_f_col)) if pts_f_col >= 0 else None,
        }

    return now_week, stats_by_title, pts_by_title



def parse_air_tab(reader: XlsxReader) -> dict[int, dict[str, Any]]:
    """Extract episode count, premiere date, and start week from optional 'Air' tab."""
    air_tab = reader.find_tab(["Air"])
    if not air_tab:
        return {}
    rows = reader.read_tab(air_tab)
    if not rows:
        return {}
    hdr = [c.strip().lower() for c in rows[0]]
    if "id" not in hdr:
        return {}
    id_col = hdr.index("id")
    ep_col = hdr.index("ep") if "ep" in hdr else -1
    start_col = hdr.index("start date") if "start date" in hdr else -1
    s_wk_col = hdr.index("s") if "s" in hdr else -1

    info: dict[int, dict[str, Any]] = {}
    for r in rows[1:]:
        mid = to_int(cell(r, id_col))
        if mid is None or mid <= 0:
            continue
        eps = to_int(cell(r, ep_col)) if ep_col >= 0 else None
        start_dt = excel_serial_to_dt(cell(r, start_col)) if start_col >= 0 else None
        aired_from = start_dt.strftime("%Y-%m-%d") if start_dt else ""
        s_wk = to_int(cell(r, s_wk_col)) if s_wk_col >= 0 else None
        info[mid] = {
            "episodes": eps if (eps and eps > 0) else "",
            "aired_from": aired_from,
            "start_week": s_wk,
        }
    return info


def parse_pts_tab(reader: XlsxReader) -> dict[tuple[str, int], dict[str, int | None]]:
    """Extract weekly FAL points keyed by (title_lower_or_id, week_num)."""
    pts_tab = reader.find_tab(["Pts", "W.PTS", "Points"])
    if not pts_tab:
        return {}
    rows = reader.read_tab(pts_tab)
    if len(rows) < 5:
        return {}

    # Find header row containing "Total" and "Watching" and "Discussion"
    hdr_idx = None
    for idx, r in enumerate(rows[:6]):
        low = [c.strip().lower() for c in r[:20]]
        if "total" in low and "watching" in low and "discussion" in low:
            hdr_idx = idx
            break
    if hdr_idx is None:
        return {}

    hdr = [c.strip().lower() for c in rows[hdr_idx]]
    id_col = hdr.index("id") if "id" in hdr[:5] else -1
    title_col = -1
    for candidate in ("anime points", "title", "anime"):
        if candidate in hdr[:6]:
            title_col = hdr.index(candidate)
            break

    # Detect week blocks by locating each "Total" column where hdr_idx-1 or hdr_idx-2 holds week 1..13
    week_row_a = rows[hdr_idx - 1] if hdr_idx >= 1 else []
    week_row_b = rows[hdr_idx - 2] if hdr_idx >= 2 else []
    week_blocks: list[tuple[int, int]] = []
    seen_weeks: set[int] = set()
    for ci, name in enumerate(hdr):
        if name != "total":
            continue
        w_val = None
        for src_row in (week_row_a, week_row_b):
            raw_w = cell(src_row, ci)
            if not raw_w:
                raw_w = cell(src_row, ci + 1)
            m = re.match(r"^(?:week\s*)?(\d+)(?:\.0)?$", raw_w, re.IGNORECASE)
            if m:
                w_num = int(m.group(1))
                if 1 <= w_num <= 13:
                    w_val = w_num
                    break
        if w_val is not None and w_val not in seen_weeks:
            # Verify next 5 cols are Watching, Discussion, Score, Dropped, Favorites
            sub = [cell(rows[hdr_idx], ci + k).lower() for k in range(6)]
            if sub[1] == "watching" and sub[2] == "discussion":
                seen_weeks.add(w_val)
                week_blocks.append((w_val, ci))

    pts_map: dict[tuple[str, int], dict[str, int | None]] = {}
    for r in rows[hdr_idx + 1 :]:
        mid = to_int(cell(r, id_col)) if id_col >= 0 else None
        title = cell(r, title_col) if title_col >= 0 else ""
        if mid is None and not title:
            continue
        keys: list[str] = []
        if mid is not None:
            keys.append(f"id:{mid}")
        if title:
            keys.append(f"t:{title.lower()}")

        for w_num, ci in week_blocks:
            entry = {
                "pts_total": to_int(cell(r, ci)),
                "pts_watching": to_int(cell(r, ci + 1)),
                "pts_discussion": to_int(cell(r, ci + 2)),
                "pts_score": to_int(cell(r, ci + 3)),
                "pts_dropped": to_int(cell(r, ci + 4)),
                "pts_favorites": to_int(cell(r, ci + 5)),
            }
            for k in keys:
                pts_map[(k, w_num)] = entry
    return pts_map


def infer_premiere_week_from_statuses(
    week_records: list[tuple[int, dict[str, Any]]],
    air_start_week: int | None = None,
) -> str:
    if air_start_week is not None:
        if air_start_week <= 1:
            return "Week 1"
        if air_start_week == 2:
            return "Week 2"
        return "Week 3+"
    for w_num, rec in sorted(week_records, key=lambda x: x[0]):
        if w_num < 1:
            continue
        status = (rec.get("status") or "").upper()
        watching = rec.get("watching") or 0
        if ("AIR" in status or "FIN" in status) and watching > 0:
            if w_num <= 1:
                return "Week 1"
            if w_num == 2:
                return "Week 2"
            return "Week 3+"
    return "TBA"


def parse_family_d(
    reader: XlsxReader,
    season_start_dt: datetime,
) -> tuple[dict[int, dict[str, Any]], dict[int, dict[int, dict[str, Any]]], dict[int, str]]:
    """Parse summer_2023 .. fall_2026 'Stats' tab (10-col repeating weekly blocks)."""
    tab = reader.find_tab(["Stats"])
    assert tab is not None
    rows = reader.read_tab(tab)

    hdr_idx = None
    for idx, r in enumerate(rows[:5]):
        low = [c.strip().lower() for c in r[:12]]
        if "id" in low and "score" in low and "watching" in low:
            hdr_idx = idx
            break
    assert hdr_idx is not None, f"Could not find header row in {tab}"

    hdr = rows[hdr_idx]
    low_hdr = [c.strip().lower() for c in hdr]
    id_col = low_hdr.index("id")
    inc_col = low_hdr.index("i") if "i" in low_hdr[:4] else (low_hdr.index("i.") if "i." in low_hdr[:4] else 1)
    title_col = low_hdr.index("anime statistics") if "anime statistics" in low_hdr[:8] else id_col + 2
    final_status_col = title_col + 1

    # Detect weekly blocks dynamically: look for week numbers (-5..14) immediately followed by Score, Watching, Dropped, Favorites, Planning
    week_blocks: list[tuple[int, int]] = []
    seen_w: set[int] = set()
    for ci in range(14, len(hdr) - 8):
        raw = hdr[ci].strip()
        m = re.match(r"^(-?\d+)(?:\.0)?$", raw)
        if not m:
            continue
        w_num = int(m.group(1))
        if -6 <= w_num <= 14 and w_num not in seen_w:
            if (
                cell(hdr, ci + 1).lower() == "score"
                and cell(hdr, ci + 2).lower() == "watching"
                and cell(hdr, ci + 5).lower() == "planning"
            ):
                seen_w.add(w_num)
                week_blocks.append((w_num, ci))

    shows_meta: dict[int, dict[str, Any]] = {}
    weekly_data: dict[int, dict[int, dict[str, Any]]] = {}  # week -> mal_id -> rec
    week_timestamps_raw: dict[int, list[float]] = {w: [] for w, _ in week_blocks}

    for r in rows[hdr_idx + 1 :]:
        mid = to_int(cell(r, id_col))
        title = cell(r, title_col)
        if mid is None or mid <= 0 or not title:
            continue
        rank_tag = cell(r, 0)
        inc_flag = cell(r, inc_col)
        final_status = cell(r, final_status_col)
        status_low = final_status.lower()

        is_blacklisted = status_low == "blck" or rank_tag.upper().startswith("B")
        is_excluded = status_low in {"excl", "excl.", "dq", "disq"}
        fal_eligible = (inc_flag == "1") and (not is_blacklisted) and (not is_excluded)
        if is_blacklisted:
            note = "Ineligible: Blacklisted in FAL season tracker"
        elif is_excluded or inc_flag == "0":
            note = f"Ineligible: Excluded in FAL season tracker ({final_status or 'I=0'})"
        else:
            note = "Eligible (Verified in FAL season tracker)"

        shows_meta[mid] = {
            "mal_id": mid,
            "title": title,
            "fal_eligible": fal_eligible,
            "eligibility_note": note,
            "final_status": final_status,
        }

        for w_num, ci in week_blocks:
            w_status = cell(r, ci)
            score = to_float(cell(r, ci + 1))
            watching = to_int(cell(r, ci + 2))
            dropped = to_int(cell(r, ci + 3))
            favorites = to_int(cell(r, ci + 4))
            planning = to_int(cell(r, ci + 5))
            disc = to_int(cell(r, ci + 6))
            all_disc = to_int(cell(r, ci + 7))
            stats_time = excel_serial_to_dt(cell(r, ci + 8))

            # Skip completely empty cells (e.g., weeks not yet recorded in ongoing fall_2026, or before a show was added)
            if watching is None and planning is None and favorites is None and score is None and not w_status:
                continue

            if stats_time is not None:
                week_timestamps_raw[w_num].append(stats_time.timestamp())

            weekly_data.setdefault(w_num, {})[mid] = {
                "status": w_status or final_status,
                "score": score if (score and score > 0) else None,
                "watching": watching,
                "completed": None,
                "dropped": dropped,
                "favorites": favorites,
                "plan_to_watch": planning,
                "discussion": disc,
                "all_discussion": all_disc,
            }

    # Resolve one canonical UTC timestamp per week
    week_ts_iso: dict[int, str] = {}
    for w_num, _ in week_blocks:
        if w_num not in weekly_data:
            continue
        ts_list = week_timestamps_raw.get(w_num) or []
        if ts_list:
            med_dt = datetime.fromtimestamp(statistics.median(ts_list), tz=timezone.utc)
        else:
            med_dt = season_start_dt + timedelta(weeks=w_num)
        week_ts_iso[w_num] = dt_to_iso_minute(med_dt)

    return shows_meta, weekly_data, week_ts_iso


def parse_spring_2023(
    reader: XlsxReader,
    season_start_dt: datetime,
) -> tuple[dict[int, dict[str, Any]], dict[int, dict[int, dict[str, Any]]], dict[int, str]]:
    """Parse spring_2023 ('W.Stats' + 'Stats' tabs)."""
    w_tab = reader.find_tab(["W.Stats"])
    s_tab = reader.find_tab(["Stats"])
    assert w_tab is not None
    w_rows = reader.read_tab(w_tab)
    s_rows = reader.read_tab(s_tab) if s_tab else []

    status_by_id: dict[int, str] = {}
    if len(s_rows) >= 4:
        for r in s_rows[3:]:
            mid = to_int(cell(r, 1))
            if mid:
                status_by_id[mid] = cell(r, 4)

    # W.Stats: R1 has week numbers, R2 has week label + Excel timestamp, R3 has column names
    hdr = w_rows[2]
    r2 = w_rows[1]
    week_blocks: list[tuple[int, int, datetime | None]] = []
    for ci in range(4, len(hdr) - 5):
        if cell(hdr, ci).lower() == "status" and cell(hdr, ci + 1).lower() == "score" and cell(hdr, ci + 2).lower() == "watching":
            raw_w = cell(r2, ci) or cell(w_rows[0], ci)
            w_num = to_int(raw_w)
            dt = excel_serial_to_dt(cell(r2, ci + 1))
            if w_num is not None:
                week_blocks.append((w_num, ci, dt))

    shows_meta: dict[int, dict[str, Any]] = {}
    weekly_data: dict[int, dict[int, dict[str, Any]]] = {}
    week_ts_iso: dict[int, str] = {}

    for w_num, _, dt in week_blocks:
        use_dt = dt or (season_start_dt + timedelta(weeks=w_num))
        week_ts_iso[w_num] = dt_to_iso_minute(use_dt)

    for r in w_rows[3:]:
        mid = to_int(cell(r, 1))
        title = cell(r, 3)
        if mid is None or mid <= 0 or not title:
            continue
        final_st = status_by_id.get(mid, "")
        is_excl = final_st.lower().startswith("excl") or final_st.lower() == "blck"
        shows_meta[mid] = {
            "mal_id": mid,
            "title": title,
            "fal_eligible": not is_excl,
            "eligibility_note": (
                f"Ineligible: {final_st}" if is_excl else "Eligible (Verified in FAL season tracker)"
            ),
            "final_status": final_st,
        }
        for w_num, ci, _ in week_blocks:
            st = cell(r, ci)
            score = to_float(cell(r, ci + 1))
            watching = to_int(cell(r, ci + 2))
            dropped = to_int(cell(r, ci + 3))
            favorites = to_int(cell(r, ci + 4))
            planning = to_int(cell(r, ci + 5))
            if watching is None and planning is None and favorites is None and not st:
                continue
            weekly_data.setdefault(w_num, {})[mid] = {
                "status": st,
                "score": score if (score and score > 0) else None,
                "watching": watching,
                "completed": None,
                "dropped": dropped,
                "favorites": favorites,
                "plan_to_watch": planning,
                "discussion": None,
                "all_discussion": None,
            }

    return shows_meta, weekly_data, week_ts_iso


def parse_winter_2023(
    reader: XlsxReader,
    season_start_dt: datetime,
) -> tuple[dict[int, dict[str, Any]], dict[int, dict[int, dict[str, Any]]], dict[int, str]]:
    """Parse winter_2023 ('Weekly Stats' tab)."""
    tab = reader.find_tab(["Weekly Stats"])
    assert tab is not None
    rows = reader.read_tab(tab)
    r1, r2, r3 = rows[0], rows[1], rows[2]

    week_blocks: list[tuple[int, int, datetime | None]] = []
    for ci in range(4, len(r3) - 9):
        if cell(r3, ci).lower() == "refresh time" and cell(r3, ci + 1).lower() == "status":
            w_num = to_int(cell(r1, ci))
            if w_num is None:
                m_w = re.search(r"week\s*(-?\d+)", cell(r2, ci), re.IGNORECASE)
                if m_w:
                    w_num = int(m_w.group(1))
                elif week_blocks:
                    w_num = week_blocks[-1][0] + 1
            dt = excel_serial_to_dt(cell(r2, ci + 2))
            if w_num is not None:
                week_blocks.append((w_num, ci, dt))

    shows_meta: dict[int, dict[str, Any]] = {}
    weekly_data: dict[int, dict[int, dict[str, Any]]] = {}
    week_ts_iso: dict[int, str] = {}

    for w_num, _, dt in week_blocks:
        use_dt = dt or (season_start_dt + timedelta(weeks=w_num))
        week_ts_iso[w_num] = dt_to_iso_minute(use_dt)

    for r in rows[3:]:
        mid = to_int(cell(r, 1))
        title = cell(r, 3)
        if mid is None or mid <= 0 or not title:
            continue
        shows_meta[mid] = {
            "mal_id": mid,
            "title": title,
            "fal_eligible": True,
            "eligibility_note": "Eligible (FakeFAL Winter 2023 tracker)",
            "final_status": "",
        }
        for w_num, ci, _ in week_blocks:
            st = cell(r, ci + 1)
            score = to_float(cell(r, ci + 2))
            watching = to_int(cell(r, ci + 3))
            completed = to_int(cell(r, ci + 4))
            dropped = to_int(cell(r, ci + 5))
            favorites = to_int(cell(r, ci + 6))
            disc = to_int(cell(r, ci + 7))
            all_disc = to_int(cell(r, ci + 8))
            planning = to_int(cell(r, ci + 9))
            if watching is None and planning is None and favorites is None and not st:
                continue
            # Normalize watching to Watching+Completed when finished (consistent with FAL rules & later sheets)
            eff_watching = watching
            if completed and completed > 0 and "finish" in st.lower():
                eff_watching = (watching or 0) + completed
            weekly_data.setdefault(w_num, {})[mid] = {
                "status": st,
                "score": score if (score and score > 0) else None,
                "watching": eff_watching,
                "completed": completed,
                "dropped": dropped,
                "favorites": favorites,
                "plan_to_watch": planning,
                "discussion": disc,
                "all_discussion": all_disc,
            }

    return shows_meta, weekly_data, week_ts_iso


def parse_fall_2022(
    reader: XlsxReader,
    season_start_dt: datetime,
) -> tuple[dict[int, dict[str, Any]], dict[int, dict[int, dict[str, Any]]], dict[int, str]]:
    """Parse fall_2022 ('Anime' tab, 7-col weekly blocks for Week 1..13)."""
    tab = reader.find_tab(["Anime"])
    assert tab is not None
    rows = reader.read_tab(tab)
    r1, r2 = rows[0], rows[1]

    week_blocks: list[tuple[int, int, datetime | None]] = []
    for ci in range(14, len(r2) - 6):
        if cell(r2, ci).lower() == "status" and cell(r2, ci + 1).lower() == "score" and cell(r2, ci + 3).lower() == "watching":
            m = re.search(r"week\s*(\d+)", cell(r1, ci), re.IGNORECASE)
            if not m:
                continue
            w_num = int(m.group(1))
            dt = excel_serial_to_dt(cell(r1, ci + 2)) or excel_serial_to_dt(cell(r1, ci + 3))
            week_blocks.append((w_num, ci, dt))

    shows_meta: dict[int, dict[str, Any]] = {}
    weekly_data: dict[int, dict[int, dict[str, Any]]] = {}
    week_ts_iso: dict[int, str] = {}

    for w_num, _, dt in week_blocks:
        use_dt = dt or (season_start_dt + timedelta(weeks=w_num))
        week_ts_iso[w_num] = dt_to_iso_minute(use_dt)

    for r in rows[2:]:
        mid = to_int(cell(r, 1))
        title = cell(r, 5)
        if mid is None or mid <= 0 or not title:
            continue
        shows_meta[mid] = {
            "mal_id": mid,
            "title": title,
            "fal_eligible": True,
            "eligibility_note": "Eligible (Verified in FAL Fall 2022 tracker)",
            "final_status": "",
        }
        for w_num, ci, _ in week_blocks:
            st = cell(r, ci)
            score = to_float(cell(r, ci + 1))
            favorites = to_int(cell(r, ci + 2))
            watching = to_int(cell(r, ci + 3))
            completed = to_int(cell(r, ci + 4))
            dropped = to_int(cell(r, ci + 5))
            disc = to_int(cell(r, ci + 6))
            if watching is None and favorites is None and score is None and not st:
                continue
            eff_watching = watching
            if completed and completed > 0 and "finish" in st.lower():
                eff_watching = (watching or 0) + completed
            weekly_data.setdefault(w_num, {})[mid] = {
                "status": st,
                "score": score if (score and score > 0) else None,
                "watching": eff_watching,
                "completed": completed,
                "dropped": dropped,
                "favorites": favorites,
                "plan_to_watch": None,
                "discussion": disc,
                "all_discussion": None,
            }

    return shows_meta, weekly_data, week_ts_iso


def import_season(slug: str, xlsx_path: Path, data_root: Path = DATA_ROOT) -> dict[str, Any]:
    meta_defaults = HISTORICAL_CATALOG[slug]
    with XlsxReader(xlsx_path) as reader:
        season_meta = parse_info_tab(reader, slug, meta_defaults)
        season_start_dt = parse_utc(season_meta["season_start_utc"])
        air_info = parse_air_tab(reader)
        pts_map = parse_pts_tab(reader)

        if slug == "fall_2022":
            shows_meta, weekly_data, week_ts_iso = parse_fall_2022(reader, season_start_dt)
        elif slug == "winter_2023":
            shows_meta, weekly_data, week_ts_iso = parse_winter_2023(reader, season_start_dt)
        elif slug == "spring_2023":
            shows_meta, weekly_data, week_ts_iso = parse_spring_2023(reader, season_start_dt)
        else:
            shows_meta, weekly_data, week_ts_iso = parse_family_d(reader, season_start_dt)
            now_wk, now_stats, now_pts = parse_now_tab(reader)
            cur_wk = now_wk or season_meta.get("true_current_week")
            refresh_ts = season_meta.get("last_stats_refresh_utc")
            if (
                season_meta.get("season_status") == "ongoing"
                and cur_wk is not None
                and now_stats
            ):
                existing_ts = week_ts_iso.get(cur_wk)
                is_newer = (
                    refresh_ts is not None
                    and (existing_ts is None or parse_utc(refresh_ts) > parse_utc(existing_ts))
                )
                if is_newer or cur_wk not in weekly_data:
                    title_to_mid = {sm["title"].lower(): mid for mid, sm in shows_meta.items()}
                    wk_bucket = weekly_data.setdefault(cur_wk, {})
                    for tkey, rec in now_stats.items():
                        mid = title_to_mid.get(tkey)
                        if mid is None:
                            continue
                        wk_bucket[mid] = rec
                        if tkey in now_pts:
                            pts_map[(f"id:{mid}", cur_wk)] = now_pts[tkey]
                            pts_map[(f"t:{tkey}", cur_wk)] = now_pts[tkey]
                    if refresh_ts:
                        week_ts_iso[cur_wk] = refresh_ts
                    elif cur_wk not in week_ts_iso:
                        week_ts_iso[cur_wk] = dt_to_iso_minute(season_start_dt + timedelta(weeks=cur_wk))

    # Filter out empty weeks (e.g., future weeks in ongoing fall_2026) and sort chronologically
    ordered_weeks = sorted(w for w in weekly_data if weekly_data[w])
    # Deduplicate timestamps if two week columns ever resolved to the exact same minute
    used_ts: set[str] = set()
    for w in ordered_weeks:
        ts = week_ts_iso[w]
        if ts in used_ts:
            dt = parse_utc(ts) + timedelta(minutes=1)
            ts = dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        used_ts.add(ts)
        week_ts_iso[w] = ts

    # Build normalized shows.csv, slim history.csv, and fal_weekly.csv
    per_show_weeks: dict[int, list[tuple[int, dict[str, Any]]]] = {}
    for w in ordered_weeks:
        for mid, rec in weekly_data[w].items():
            per_show_weeks.setdefault(mid, []).append((w, rec))

    show_rows: list[dict[str, Any]] = []
    history_rows: list[dict[str, Any]] = []
    fal_weekly_rows: list[dict[str, Any]] = []

    for mid in sorted(shows_meta.keys()):
        sm = shows_meta[mid]
        title = sm["title"]
        air = air_info.get(mid, {})
        episodes = air.get("episodes", "")
        aired_from = air.get("aired_from", "")
        w_records = per_show_weeks.get(mid, [])
        fal_prem_week = infer_premiere_week_from_statuses(w_records, air.get("start_week"))
        is_seq = infer_is_sequel_from_titles({"title": title})

        first_ts = week_ts_iso[w_records[0][0]] if w_records else season_meta["season_start_utc"]
        last_ts = week_ts_iso[w_records[-1][0]] if w_records else season_meta["season_end_utc"]

        show_rows.append(
            {
                "mal_id": mid,
                "title": title,
                "title_english": "",
                "mal_url": f"https://myanimelist.net/anime/{mid}",
                "type": "TV",
                "source": "",
                "studios": "",
                "duration": "",
                "is_sequel": str(bool(is_seq)),
                "latest_episodes": episodes,
                "latest_aired_from": aired_from,
                "latest_fal_premiere_week": fal_prem_week,
                "fal_eligible": str(bool(sm["fal_eligible"])),
                "eligibility_note": sm["eligibility_note"],
                "first_seen_utc": first_ts,
                "last_seen_utc": last_ts,
            }
        )

    for w in ordered_weeks:
        ts = week_ts_iso[w]
        for mid in sorted(weekly_data[w].keys()):
            sm = shows_meta[mid]
            rec = weekly_data[w][mid]
            air = air_info.get(mid, {})
            episodes = air.get("episodes", "")
            aired_from = air.get("aired_from", "")
            fal_prem_week = infer_premiere_week_from_statuses(per_show_weeks.get(mid, []), air.get("start_week"))

            ptw = rec["plan_to_watch"]
            fav = rec["favorites"]
            watching = rec["watching"]
            completed = rec["completed"]
            dropped = rec["dropped"]
            score = rec["score"]

            ratio = f"{fav / ptw:.6f}" if (ptw is not None and ptw > 0 and fav is not None) else ""
            score_str = f"{score:.2f}" if (score is not None and score > 0) else ""

            # Approximate total members where available (watching + dropped + plan_to_watch)
            members_val: int | str = ""
            if any(x is not None for x in (watching, dropped, ptw)):
                members_val = (watching or 0) + (dropped or 0) + (ptw or 0)

            history_rows.append(
                {
                    "timestamp_utc": ts,
                    "mal_id": mid,
                    "episodes": episodes,
                    "aired_from": aired_from,
                    "fal_premiere_week": fal_prem_week,
                    "fal_eligible": str(bool(sm["fal_eligible"])),
                    "members": members_val,
                    "plan_to_watch": ptw if ptw is not None else "",
                    "watching": watching if watching is not None else "",
                    "completed": completed if completed is not None else "",
                    "on_hold": "",
                    "dropped": dropped if dropped is not None else "",
                    "favorites": fav if fav is not None else "",
                    "fav_to_ptw_ratio": ratio,
                    "score": score_str,
                    "scored_by": "",
                }
            )

            pts = pts_map.get((f"id:{mid}", w)) or pts_map.get((f"t:{sm['title'].lower()}", w)) or {}
            disc_val = rec["discussion"]
            all_disc_val = rec["all_discussion"]
            pts_disc_val = pts.get("pts_discussion")
            pts_tot_val = pts.get("pts_total")

            # Guardrail: if a sheet skipped W12 (e.g., Spring 2026), its W13 formula
            # (=all_disc_13 - all_disc_12) can degenerate to cumulative all_disc_13.
            # Recover the true delta from the latest prior week's all_discussion.
            if w == 13 and disc_val is not None and all_disc_val is not None and disc_val == all_disc_val:
                prior_alld = [
                    r_prev["all_discussion"]
                    for pw, r_prev in per_show_weeks.get(mid, [])
                    if pw < 13 and r_prev.get("all_discussion") is not None and r_prev["all_discussion"] > 0
                ]
                if prior_alld:
                    repaired_disc = max(0, all_disc_val - prior_alld[-1])
                    if pts_disc_val is not None and pts_tot_val is not None:
                        repaired_pts_disc = repaired_disc * 150
                        pts_tot_val = pts_tot_val - pts_disc_val + repaired_pts_disc
                        pts_disc_val = repaired_pts_disc
                    disc_val = repaired_disc

            fal_weekly_rows.append(
                {
                    "fal_week": w,
                    "timestamp_utc": ts,
                    "mal_id": mid,
                    "title": sm["title"],
                    "fal_eligible": str(bool(sm["fal_eligible"])),
                    "status": rec["status"],
                    "score": score_str,
                    "watching": watching if watching is not None else "",
                    "completed": completed if completed is not None else "",
                    "dropped": dropped if dropped is not None else "",
                    "favorites": fav if fav is not None else "",
                    "plan_to_watch": ptw if ptw is not None else "",
                    "discussion": disc_val if disc_val is not None else "",
                    "all_discussion": all_disc_val if all_disc_val is not None else "",
                    "pts_total": pts_tot_val if pts_tot_val is not None else "",
                    "pts_watching": pts.get("pts_watching") if pts.get("pts_watching") is not None else "",
                    "pts_discussion": pts_disc_val if pts_disc_val is not None else "",
                    "pts_score": pts.get("pts_score") if pts.get("pts_score") is not None else "",
                    "pts_dropped": pts.get("pts_dropped") if pts.get("pts_dropped") is not None else "",
                    "pts_favorites": pts.get("pts_favorites") if pts.get("pts_favorites") is not None else "",
                }
            )

    out_dir = data_root / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    with (out_dir / "shows.csv").open("w", encoding="utf-8", newline="") as f:
        w_csv = csv.DictWriter(f, fieldnames=SHOWS_COLUMNS)
        w_csv.writeheader()
        w_csv.writerows(show_rows)

    with (out_dir / "history.csv").open("w", encoding="utf-8", newline="") as f:
        w_csv = csv.DictWriter(f, fieldnames=HISTORY_COLUMNS)
        w_csv.writeheader()
        w_csv.writerows(history_rows)

    with (out_dir / "fal_weekly.csv").open("w", encoding="utf-8", newline="") as f:
        w_csv = csv.DictWriter(f, fieldnames=FAL_WEEKLY_COLUMNS)
        w_csv.writeheader()
        w_csv.writerows(fal_weekly_rows)

    season_meta["weeks_recorded"] = ordered_weeks
    season_meta["shows_count"] = len(show_rows)
    season_meta["eligible_count"] = sum(1 for r in show_rows if r["fal_eligible"] == "True")
    season_meta["history_rows"] = len(history_rows)

    (out_dir / "season_meta.json").write_text(json.dumps(season_meta, indent=2) + "\n", encoding="utf-8")
    return season_meta


def download_sheet_xlsx(sheet_id: str, dest_path: Path, timeout: int = 90) -> Path:
    """Download a public Google Sheet directly as .xlsx via its export URL."""
    import requests

    url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=xlsx"
    headers = {"User-Agent": "fal-team-planning/1.0 (https://github.com/CubeJerry/fal_team_planning)"}
    resp = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True)
    resp.raise_for_status()
    content = resp.content
    if not content[:2] == b"PK":
        raise RuntimeError(
            f"Google Sheets export for {sheet_id} did not return a valid .xlsx archive "
            f"(content-type={resp.headers.get('content-type')}, bytes={len(content)})"
        )
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    dest_path.write_bytes(content)
    return dest_path


def find_ongoing_sheet_seasons(data_root: Path = DATA_ROOT) -> list[str]:
    """Return catalog seasons whose local season_meta.json (or catalog default) is still 'ongoing'."""
    ongoing: list[str] = []
    for slug, defaults in HISTORICAL_CATALOG.items():
        meta_path = data_root / slug / "season_meta.json"
        if meta_path.exists():
            try:
                meta = json.loads(meta_path.read_text(encoding="utf-8"))
                status = str(meta.get("season_status", "")).strip().lower()
            except Exception:
                status = str(defaults.get("season_status", "")).strip().lower()
        else:
            status = str(defaults.get("season_status", "")).strip().lower()
        if status == "ongoing":
            ongoing.append(slug)
    return ongoing


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Import historical FAL .xlsx spreadsheets into data/<season>/.")
    parser.add_argument(
        "--sheets-dir",
        type=Path,
        default=None,
        help="Directory containing <season_slug>.xlsx files (e.g. fall_2022.xlsx .. fall_2026.xlsx)",
    )
    parser.add_argument(
        "--season",
        type=str,
        default=None,
        help="Import a single season slug (default: import all matching files in --sheets-dir)",
    )
    parser.add_argument(
        "--download",
        action="store_true",
        help="Download target season spreadsheet(s) directly from Google Sheets export URL into a temp dir (or --sheets-dir)",
    )
    parser.add_argument(
        "--sync-ongoing",
        action="store_true",
        help="Automatically download and re-import all catalog seasons currently marked season_status='ongoing'",
    )
    parser.add_argument(
        "--rebuild-summaries",
        action="store_true",
        help="Run scripts/build_summary.py for each imported season so daily_growth.csv, latest_summary.md, and data/index.json stay in sync",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if args.sync_ongoing:
        targets = find_ongoing_sheet_seasons(DATA_ROOT)
        if not targets:
            print("[OK] No ongoing retrospective FAL sheet seasons to sync.")
            return 0
        args.download = True
    elif args.season:
        if args.season not in HISTORICAL_CATALOG:
            print(f"[ERROR] Unknown season slug '{args.season}' in HISTORICAL_CATALOG.", file=sys.stderr)
            return 1
        targets = [args.season]
    else:
        targets = list(HISTORICAL_CATALOG.keys())

    if not args.download and args.sheets_dir is None:
        print("[ERROR] Specify --sheets-dir, --download, or --sync-ongoing.", file=sys.stderr)
        return 2

    tmp_ctx = tempfile.TemporaryDirectory(prefix="fal_sheets_") if (args.download and args.sheets_dir is None) else None
    sheets_dir = Path(tmp_ctx.name) if tmp_ctx is not None else args.sheets_dir
    assert sheets_dir is not None

    imported_slugs: list[str] = []
    try:
        for slug in targets:
            xlsx_path = sheets_dir / f"{slug}.xlsx"
            if args.download:
                sheet_id = HISTORICAL_CATALOG[slug]["sheet_id"]
                print(f"[DL] {slug}: exporting Google Sheet {sheet_id} ...")
                download_sheet_xlsx(sheet_id, xlsx_path)
            elif not xlsx_path.exists():
                print(f"[SKIP] {slug}: {xlsx_path} not found")
                continue

            meta = import_season(slug, xlsx_path)
            weeks = meta["weeks_recorded"]
            w_range = f"W{weeks[0]}..W{weeks[-1]}" if weeks else "none"
            print(
                f"[OK] {slug:12s} | status={meta['season_status']:7s} | shows={meta['shows_count']:3d} "
                f"(elig={meta['eligible_count']:2d}) | weeks={len(weeks):2d} ({w_range:9s}) | "
                f"rows={meta['history_rows']:4d} | ace={meta['ace_threshold']:,} | fakefal={meta['is_fakefal']}"
            )
            imported_slugs.append(slug)

        if args.rebuild_summaries and imported_slugs:
            build_script = SCRIPT_DIR / "build_summary.py"
            for slug in imported_slugs:
                subprocess.run([sys.executable, str(build_script), "--season", slug], check=True)
    finally:
        if tmp_ctx is not None:
            tmp_ctx.cleanup()

    print(f"\nImported {len(imported_slugs)} retrospective season(s) into {DATA_ROOT}/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())


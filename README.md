# Fantasy Anime League (FAL) — Longitudinal Seasonal MAL Tracker

An evergreen, automated MyAnimeList data collection pipeline and multi-season longitudinal database for **Fantasy Anime League (FAL)**.

Twice daily via GitHub Actions, this repository collects seasonal MAL statistics through a clean REST API (no fragile browser/HTML scraping), permanently stores normalized per-season datasets under `data/<season_slug>/` (`shows.csv` + slim append-only `history.csv`), regenerates compact AI-readable summaries and daily time-series CSVs, and maintains a master cross-season catalog (`data/index.json`) ready for long-term longitudinal analysis and daily Gemini Scheduled Action scouting reports.

> **Currently Tracked Season:** **Winter 2027** (`data/winter_2027/`) — managed in [`config/seasons.json`](config/seasons.json).
> **Automatic Future-Season Rollover:** Enabled by default (`auto_rollover` in [`config/seasons.json`](config/seasons.json)). Each upcoming season (`spring_2027`, `summer_2027`, `fall_2027`, `winter_2028`, …) automatically starts creating its `data/<season_slug>/` folder and collecting `shows.csv` + `history.csv` **60 days before** the season starts, and automatically stops polling **7 days after** its 13-week FAL game ends. You can also force any season ON early (`"enabled": true`), OFF (`"enabled": false`), or pause everything globally (`"tracking_enabled": false`).

> **API Endpoint Note:** Because the public Jikan v4 server (`https://api.jikan.moe/v4`) was officially discontinued on October 1, 2026, `scripts/fetch_mal_stats.py` defaults to **[Tenrai API v1](https://tenrai.org/)** (`https://api.tenrai.org/v1`)—the free, authless, Jikan-v4-schema-compatible successor—while remaining 100% compatible with any self-hosted Jikan v4 server via `--base-url` or `MAL_API_BASE_URL`.

---

## Evergreen & Active Raw Endpoints (`raw.githubusercontent.com`)

### Evergreen Multi-Season Endpoints
- **Master Multi-Season Database Index:** [`data/index.json`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/index.json)


### Currently Tracked Season: Winter 2027 (`winter_2027`)
- **Latest Summary (Markdown):** [`data/winter_2027/latest_summary.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/latest_summary.md)
- **Latest Summary (JSON):** [`data/winter_2027/latest_summary.json`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/latest_summary.json)
- **Show Metadata Catalog (CSV):** [`data/winter_2027/shows.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/shows.csv)
- **Slim Snapshot History (Append-Only CSV):** [`data/winter_2027/history.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/history.csv)
- **Daily Longitudinal Series (CSV):** [`data/winter_2027/daily_growth.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/daily_growth.csv)
- **Archived Season Rules & Schedule:** [`docs/winter_2027_rules.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/docs/winter_2027_rules.md)

### Retrospective Historical Database (17 Seasons: Fall 2022 – Fall 2026)
Imported from the shared community FAL / FakeFAL tracking spreadsheets cataloged on [YuukiTheFlash's MAL Blog (`eid=909159`)](https://myanimelist.net/blog.php?eid=909159) (plus the verified Fall 2025 shared sheet) into the exact same normalized `shows.csv` + `history.csv` schema for cross-season longitudinal studies:

| Season | Folder | Type | Status | Snapshots | Eligible | Ace Cap | Participants |
| :--- | :--- | :---: | :---: | :---: | :---: | ---: | ---: |
| **Fall 2022** | [`data/fall_2022/`](data/fall_2022/) | Official FAL | Ended | 13 (W1–W13) | 44 | 85,000 | 39,086 |
| **Winter 2023** | [`data/winter_2023/`](data/winter_2023/) | FakeFAL | Ended | 14 (W0–W13) | 50 | 85,000 | 18 |
| **Spring 2023** | [`data/spring_2023/`](data/spring_2023/) | Official FAL | Ended | 15 (W−1–W13) | 25 | 80,000 | 35,865 |
| **Summer 2023** | [`data/summer_2023/`](data/summer_2023/) | Official FAL | Ended | 18 (W−4–W13) | 25 | 75,000 | 30,172 |
| **Fall 2023** | [`data/fall_2023/`](data/fall_2023/) | Official FAL | Ended | 18 (W−4–W13) | 32 | 80,000 | 24,136 |
| **Winter 2024** | [`data/winter_2024/`](data/winter_2024/) | Official FAL | Ended | 18 (W−4–W13) | 34 | 65,000 | 23,628 |
| **Spring 2024** | [`data/spring_2024/`](data/spring_2024/) | Official FAL | Ended | 18 (W−4–W13) | 38 | 70,000 | 27,278 |
| **Summer 2024** | [`data/summer_2024/`](data/summer_2024/) | FakeFAL | Ended | 18 (W−4–W13) | 41 | 60,000 | 73 |
| **Fall 2024** | [`data/fall_2024/`](data/fall_2024/) | Official FAL | Ended | 18 (W−4–W13) | 44 | 60,000 | 27,020 |
| **Winter 2025** | [`data/winter_2025/`](data/winter_2025/) | FakeFAL | Ended | 18 (W−4–W13) | 44 | 55,000 | 57 |
| **Spring 2025** | [`data/spring_2025/`](data/spring_2025/) | Official FAL | Ended | 18 (W−4–W13) | 62 | 55,000 | 23,440 |
| **Summer 2025** | [`data/summer_2025/`](data/summer_2025/) | Official FAL | Ended | 15 (W−1–W13) | 64 | 70,000 | 21,290 |
| **Fall 2025** | [`data/fall_2025/`](data/fall_2025/) | Official FAL | Ended | 14 (W0–W13) | 63 | 60,000 | 18,537 |
| **Winter 2026** | [`data/winter_2026/`](data/winter_2026/) | FakeFAL | Ended | 14 (W0–W13) | 46 | 45,000 | 38 |
| **Spring 2026** | [`data/spring_2026/`](data/spring_2026/) | Official FAL | Ended | 10 (W3–W13) | 64 | 55,000 | 18,727 |
| **Summer 2026** | [`data/summer_2026/`](data/summer_2026/) | FakeFAL | Ended | 14 (W0–W13) | 57 | 50,000 | 40 |
| **Fall 2026** | [`data/fall_2026/`](data/fall_2026/) | Official FAL | Ongoing (W11) | 13 (W−1–W11) | 58 | 50,000 | 17,025 |

*(Every season—historical and future—exposes `shows.csv`, `history.csv`, `daily_growth.csv`, `latest_summary.md`, and `latest_summary.json` under `raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/<season_slug>/...`, and retrospective seasons additionally include `fal_weekly.csv` with weekly FAL discussion counts & point breakdowns plus `season_meta.json`.)*

---

## Repository Layout

```text
.
├── .github/workflows/
│   └── update_mal_data.yml              # Twice-daily cron (01:17 & 13:17 UTC) + on-demand multi-season dispatch
├── config/
│   ├── seasons.json                     # Master ON/OFF switch, auto-rollover window & per-season overrides
│   └── winter_2027_team.example.json    # Editable team & weekly-conditions config for the DP rotation solver
├── data/
│   ├── index.json                       # Auto-generated chronological catalog of all 18+ seasons & raw URLs
│   └── <season_slug>/                   # Separate subfolder per season (fall_2022/ .. winter_2027/, ...)
│       ├── shows.csv                    # Normalized metadata table (1 row per mal_id; titles, studios, URLs)
│       ├── history.csv                  # Slim append-only stats log (NEVER pruned; identical schema across seasons)
│       ├── daily_growth.csv             # Daily/weekly longitudinal time-series with step & cumulative deltas
│       ├── latest_summary.md            # Compact AI-readable leaderboard, velocity & watchlists
│       ├── latest_summary.json          # Structured JSON summary + full snapshot timeline
│       ├── fal_weekly.csv               # (Retrospective seasons) Weekly FAL status, discussions & point breakdown
│       ├── season_meta.json             # (Retrospective seasons) Source sheet URL, Ace cap, participants & dates
│       ├── relations_cache.json         # (Live seasons) 7-day cached MAL Prequel relations
│       └── fal_official_overrides.json  # (Live seasons) Optional official FAL registration list overrides
├── docs/
│   ├── fal_strategy_guide.md            # Evergreen distilled Moozooh FAL pre-season & in-season heuristics
│   ├── gemini_scheduled_prompt.md       # Ready-to-paste daily Gemini Scheduled Action prompt
│   ├── historical_calibration.md        # Evergreen 17-season empirical modeling & discussion playbook
│   └── winter_2027_rules.md             # Season-specific FAL rules archive (add <season>_rules.md as needed)
├── scripts/
│   ├── season_config.py                 # Shared season config loader, auto-rollover & FAL calendar estimator
│   ├── fetch_mal_stats.py               # Multi-season MAL stats fetcher (Tenrai v1 / Jikan v4 compatible)
│   ├── build_summary.py                 # Joins shows.csv + history.csv -> summaries, daily_growth.csv & index.json
│   ├── query_history.py                 # Longitudinal query CLI (N days ago, date ranges, anime curves)
│   ├── optimize_rotation.py             # Exact & risk-aware DP solver for Swaps, Aces, Wildcards & gatekeeping
│   └── import_retrospective_sheets.py   # Zero-dependency importer for historical FAL .xlsx tracking sheets
└── requirements.txt
```

---

## Controlling Tracking (ON / OFF, Auto-Rollover & Switching Seasons)

### 1. Pause or Resume Automated Tracking
- **Option A (`config/seasons.json`):** Set `"tracking_enabled": false` to pause all scheduled cron runs cleanly without editing workflow YAML. Flip back to `true` to resume.
- **Option B (GitHub Repository Variable — zero commits):** In **Settings → Secrets and variables → Actions → Variables**, create `TRACKING_ENABLED` = `false` to pause scheduled runs immediately.

### 2. Automatic Future-Season Rollover (`auto_rollover`)
With `"auto_rollover.enabled": true` in [`config/seasons.json`](config/seasons.json):
- Any upcoming season (`>= earliest_season`) whose `"enabled"` is `"auto"` (or unlisted future years like `winter_2028`) **automatically** creates `data/<season_slug>/` (`shows.csv`, `history.csv`, `daily_growth.csv`, `latest_summary.{md,json}`, `fal_official_overrides.json`) starting **60 days before** the season begins, and stops polling **7 days after** its 13-week FAL game ends.
- To **override** auto-rollover for a specific season, set `"enabled": true` (start tracking early—e.g. investigate `summer_2027` right now) or `"enabled": false` (skip that season entirely).
- **Check what will run on any future date:**
  ```bash
  python scripts/season_config.py --list-enabled --at 2027-02-05   # -> winter_2027, spring_2027
  python scripts/season_config.py --list-enabled --at 2027-05-05   # -> spring_2027, summer_2027
  ```

### 3. Investigate ANY Season On Demand (No Config Edit Needed)
- **GitHub Actions UI:** Open **Actions → Update MAL Seasonal Data → Run workflow**, enter any `<season>_<year>` slug (e.g. `summer_2027`) in `season`, and optionally check `force_run`. It automatically creates `data/summer_2027/` and updates `data/index.json`.
- **CLI:**
  ```bash
  python scripts/fetch_mal_stats.py --season summer_2027
  python scripts/build_summary.py --season summer_2027
  ```

---

## Longitudinal Database & Arbitrary Date Queries

Each season is normalized into:
- `data/<season>/shows.csv` — 1 row per `mal_id` (~24 KB total, fixed size) containing static/latest metadata (`title`, `title_english`, `mal_url`, `type`, `source`, `studios`, `duration`, `is_sequel`, `eligibility_note`, `first_seen_utc`, `last_seen_utc`).
- `data/<season>/history.csv` — slim append-only snapshot log (~82 bytes/row, ~1.7 MB per full 4-month season at 2×/day) containing `(timestamp_utc, mal_id, episodes, aired_from, fal_premiere_week, fal_eligible, members, plan_to_watch, watching, completed, on_hold, dropped, favorites, fav_to_ptw_ratio, score, scored_by)`. Historical rows are **never** pruned.

Use [`scripts/query_history.py`](scripts/query_history.py) (which automatically joins `shows.csv` + `history.csv`) for ad-hoc longitudinal queries across any stored season:

```bash
# List every snapshot timestamp stored for a season
python scripts/query_history.py --season winter_2027 --list-snapshots

# Query PTW & Favorites growth over the last 5 days (works for any N days)
python scripts/query_history.py --season winter_2027 --days-ago 5

# Query growth between any two exact historical dates
python scripts/query_history.py --season winter_2027 --from 2026-12-14 --to 2026-12-19

# Point-in-time reconstruction: what did 5-day growth look like on Dec 25?
python scripts/query_history.py --season winter_2027 --as-of 2026-12-25 --days-ago 5

# Full timestamp-by-timestamp trajectory for a single anime (Markdown, JSON, or CSV)
python scripts/query_history.py --season winter_2027 --mal-id 61035 --format markdown
python scripts/query_history.py --season winter_2027 --search "Sakamoto" --format csv
```

---

## DP Rotation, Ace-Carousel & Wildcard Optimizer

Use [`scripts/optimize_rotation.py`](scripts/optimize_rotation.py) (zero external dependencies) to compute the mathematically optimal **Active 5 / Bench 3 rotation**, **Ace order** (`+75,000` / `−5,000`), **4-swap budget**, and **Wildcard choice** (`Booster +10,000` vs. `Extra Swap −5,000` in W10–W13), with an analytical Gaussian risk model (`--uncertainty`) that penalizes coin-flip Aces and near-cap landmines:

```bash
# 1. Pre-season portfolio simulation (optimizes which 5 of 8 start Active in Week 1)
python scripts/optimize_rotation.py --team-file config/winter_2027_team.example.json --optimize-start --uncertainty 0.08

# 2. Live mid-season weekly decision (update observed stats, hiatus_weeks, or overrides in your JSON)
python scripts/optimize_rotation.py --team-file my_team.json --from-week 6 --uncertainty 0.06

# 3. Historical or ongoing-season backtest directly from data/<season>/fal_weekly.csv
python scripts/optimize_rotation.py --season fall_2026 --from-week 12 --swaps-used 3 \
  --active "Ao no Hako Season 2,Koori no Jouheki 2nd Season,Seitokai ni mo Ana wa Aru!,Yasei no Last Boss ga Arawareta! 2nd Season,Hotaru no Yomeiri" \
  --already-aced "Ao no Hako Season 2,Koori no Jouheki 2nd Season,Seitokai ni mo Ana wa Aru!,Hotaru no Yomeiri,Tensei shitara Ken deshita II" \
  --team "Ao no Hako Season 2,Koori no Jouheki 2nd Season,Seitokai ni mo Ana wa Aru!,Yasei no Last Boss ga Arawareta! 2nd Season,Hotaru no Yomeiri,Tensei shitara Ken deshita II,Doumo,Ranma"
```

Per-show JSON fields support **any weekly condition**: `premiere_week`, `days_before_w1_cutoff` (models W1 broadcast-day gatekeeping), `finale_week` / `disc_shape` (`w12_finale`, `w13_finale`, `early_finale`, `ep1_spike`, `backloaded`), `score_drift_total`, `hiatus_weeks`, `observed` (auto-anchors future weeks to live actuals), and week-specific `overrides`.

---

## Local Setup & Official Registration Overrides

```bash
pip install -r requirements.txt

# Fetch and summarize all currently active seasons in config/seasons.json
python scripts/fetch_mal_stats.py --all-enabled
python scripts/build_summary.py --all-enabled
```

Once MAL opens official FAL registration for a season, you can optionally populate `data/<season>/fal_official_overrides.json` with confirmed ONA inclusions (`official_eligible_mal_ids`), exclusions (`official_ineligible_mal_ids`), or restricted-pool IDs (`restricted_pool_mal_ids`).

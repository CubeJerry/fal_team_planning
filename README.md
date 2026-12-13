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

*(Every future season automatically exposes the exact same files under `raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/<season_slug>/...` and is indexed in `data/index.json`.)*

---

## Repository Layout

```text
.
├── .github/workflows/
│   └── update_mal_data.yml              # Twice-daily cron (01:17 & 13:17 UTC) + on-demand multi-season dispatch
├── config/
│   └── seasons.json                     # Master ON/OFF switch, auto-rollover window & per-season overrides
├── data/
│   ├── index.json                       # Auto-generated catalog of all tracked seasons & raw URLs
│   └── <season_slug>/                   # Separate subfolder per season (winter_2027/, spring_2027/, ...)
│       ├── shows.csv                    # Normalized metadata table (1 row per mal_id; titles, studios, URLs)
│       ├── history.csv                  # Slim append-only stats log (NEVER pruned; ~70% smaller than flat CSV)
│       ├── daily_growth.csv             # Daily longitudinal time-series with DoD & cumulative deltas
│       ├── latest_summary.md            # Compact AI-readable leaderboard, velocity & watchlists
│       ├── latest_summary.json          # Structured JSON summary + full snapshot timeline
│       ├── relations_cache.json         # 7-day cached MAL Prequel relations
│       └── fal_official_overrides.json  # Optional official FAL registration list overrides
├── docs/
│   ├── fal_strategy_guide.md            # Evergreen distilled Moozooh FAL pre-season & in-season heuristics
│   ├── gemini_scheduled_prompt.md       # Ready-to-paste daily Gemini Scheduled Action prompt
│   └── winter_2027_rules.md             # Season-specific FAL rules archive (add <season>_rules.md as needed)
├── scripts/
│   ├── season_config.py                 # Shared season config loader, auto-rollover & FAL calendar estimator
│   ├── fetch_mal_stats.py               # Multi-season MAL stats fetcher (Tenrai v1 / Jikan v4 compatible)
│   ├── build_summary.py                 # Joins shows.csv + history.csv -> summaries, daily_growth.csv & index.json
│   └── query_history.py                 # Longitudinal query CLI (N days ago, date ranges, anime curves)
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

## Local Setup & Official Registration Overrides

```bash
pip install -r requirements.txt

# Fetch and summarize all currently active seasons in config/seasons.json
python scripts/fetch_mal_stats.py --all-enabled
python scripts/build_summary.py --all-enabled
```

Once MAL opens official FAL registration for a season, you can optionally populate `data/<season>/fal_official_overrides.json` with confirmed ONA inclusions (`official_eligible_mal_ids`), exclusions (`official_ineligible_mal_ids`), or restricted-pool IDs (`restricted_pool_mal_ids`).

# Fantasy Anime League (FAL) — Longitudinal Seasonal MAL Tracker

An evergreen, automated MyAnimeList data collection pipeline and multi-season longitudinal database for **Fantasy Anime League (FAL)**.

Twice daily via GitHub Actions, this repository collects seasonal MAL statistics through a clean REST API (no fragile browser/HTML scraping), permanently appends every timestamped snapshot to per-season subfolders (`data/<season_slug>/`), regenerates compact AI-readable summaries and daily time-series CSVs, and maintains a master cross-season catalog (`data/index.json`) ready for long-term longitudinal analysis and daily Gemini Scheduled Action scouting reports.

> **Currently Tracked Season:** **Winter 2027** (`data/winter_2027/`) — managed in [`config/seasons.json`](config/seasons.json). Flip any future season (e.g. `spring_2027`, `summer_2027`, `fall_2027`) to `"enabled": true` to start collecting its longitudinal history in parallel or switch focus at any time.

> **API Endpoint Note:** Because the public Jikan v4 server (`https://api.jikan.moe/v4`) was officially discontinued on October 1, 2026, `scripts/fetch_mal_stats.py` defaults to **[Tenrai API v1](https://tenrai.org/)** (`https://api.tenrai.org/v1`)—the free, authless, Jikan-v4-schema-compatible successor—while remaining 100% compatible with any self-hosted Jikan v4 server via `--base-url` or `MAL_API_BASE_URL`.

---

## Evergreen & Active Raw Endpoints (`raw.githubusercontent.com`)

### Evergreen Multi-Season Endpoints
- **Master Multi-Season Database Index:** [`data/index.json`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/index.json)
- **FAL Strategy Guide (Moozooh Distilled):** [`docs/fal_strategy_guide.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/docs/fal_strategy_guide.md)
- **Daily Gemini Scheduled Action Prompt:** [`docs/gemini_scheduled_prompt.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/docs/gemini_scheduled_prompt.md)

### Currently Tracked Season: Winter 2027 (`winter_2027`)
- **Latest Summary (Markdown):** [`data/winter_2027/latest_summary.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/latest_summary.md)
- **Latest Summary (JSON):** [`data/winter_2027/latest_summary.json`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/latest_summary.json)
- **Full Snapshot History (Append-Only CSV):** [`data/winter_2027/history.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/history.csv)
- **Daily Longitudinal Series (CSV):** [`data/winter_2027/daily_growth.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2027/daily_growth.csv)
- **Archived Season Rules & Schedule:** [`docs/winter_2027_rules.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/docs/winter_2027_rules.md)

*(Any future season tracked into `data/<season_slug>/` automatically exposes the exact same four static files under `raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/<season_slug>/...` and is indexed in `data/index.json`.)*

---

## Repository Layout

```text
.
├── .github/workflows/
│   └── update_mal_data.yml              # Twice-daily cron (01:17 & 13:17 UTC) + on-demand multi-season dispatch
├── config/
│   └── seasons.json                     # Master ON/OFF switch + per-season enable toggles & rules config
├── data/
│   ├── index.json                       # Auto-generated catalog of all tracked seasons & raw URLs
│   └── <season_slug>/                   # Separate subfolder per season (e.g. winter_2027/, summer_2027/, ...)
│       ├── history.csv                  # Append-only full longitudinal snapshot log (NEVER pruned)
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
│   ├── season_config.py                 # Shared season config loader & FAL calendar estimator
│   ├── fetch_mal_stats.py               # Multi-season MAL stats fetcher (Tenrai v1 / Jikan v4 compatible)
│   ├── build_summary.py                 # Generates latest_summary.{md,json}, daily_growth.csv & data/index.json
│   └── query_history.py                 # Longitudinal query CLI (N days ago, date ranges, anime curves)
└── requirements.txt
```

---

## Controlling Tracking (ON / OFF & Switching Seasons)

### 1. Pause or Resume Automated Tracking
- **Option A (`config/seasons.json`):** Set `"tracking_enabled": false` to pause all scheduled cron runs cleanly without modifying workflow YAML. Flip back to `true` to resume.
- **Option B (GitHub Repository Variable — zero commits):** In **Settings → Secrets and variables → Actions → Variables**, create `TRACKING_ENABLED` = `false` to pause scheduled runs immediately.

### 2. Switch Seasons or Collect Multiple Seasons in Parallel
- Edit [`config/seasons.json`](config/seasons.json) and toggle `"enabled": true` / `false` on any season (e.g., keep `winter_2027` running while also enabling `spring_2027` or `summer_2027` early so longitudinal data is already waiting when that season starts).
- **Investigate ANY season on demand (no config edit required):**
  - **GitHub Actions UI:** Open **Actions → Update MAL Seasonal Data → Run workflow**, enter any `<season>_<year>` slug (e.g. `summer_2027`) in `season`, and optionally check `force_run`. It automatically creates `data/summer_2027/` and updates `data/index.json`.
  - **CLI:**
    ```bash
    python scripts/fetch_mal_stats.py --season summer_2027
    python scripts/build_summary.py --season summer_2027
    ```
  - Seasons without official MAL rules published yet automatically estimate standard 13-week Sunday 22:00 UTC cutoffs until official dates and blacklists are added to `config/seasons.json`.

---

## Longitudinal Database & Arbitrary Date Queries

Every fetch appends full snapshot rows to `data/<season>/history.csv` (historical rows are **never** discarded), and `build_summary.py` maintains `data/<season>/daily_growth.csv` with day-over-day and cumulative deltas since each show's first observation.

Use [`scripts/query_history.py`](scripts/query_history.py) for ad-hoc longitudinal queries across any stored season:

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
python scripts/query_history.py --season winter_2027 --mal-id 56732 --format markdown
python scripts/query_history.py --season winter_2027 --search "Mashle" --format csv
```

---

## Local Setup & Official Registration Overrides

```bash
pip install -r requirements.txt

# Fetch and summarize all currently enabled seasons in config/seasons.json
python scripts/fetch_mal_stats.py --all-enabled
python scripts/build_summary.py --all-enabled
```

Once MAL opens official FAL registration for a season, you can optionally populate `data/<season>/fal_official_overrides.json` with confirmed ONA inclusions (`official_eligible_mal_ids`), exclusions (`official_ineligible_mal_ids`), or restricted-pool IDs (`restricted_pool_mal_ids`).

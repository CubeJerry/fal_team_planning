# Winter 2027 Fantasy Anime League (FAL) — Pre-Season Data Tracker

Automated MyAnimeList pre-season tracking pipeline for the **Winter 2027 Fantasy Anime League (FAL)**. Twice daily via GitHub Actions, this repository collects Winter 2027 anime statistics through the **Jikan API v4** (no HTML scraping), applies the official Winter 2027 FAL rules, appends a timestamped history snapshot, and regenerates compact Markdown/JSON summaries designed for daily Gemini Scheduled Action scouting reports.

## Key Static Endpoints (`raw.githubusercontent.com`)

- **Winter 2027 FAL Rules & Schedule:** [`docs/winter_2027_rules.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/docs/winter_2027_rules.md)
- **FAL Strategy Guide (Moozooh Distilled):** [`docs/fal_strategy_guide.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/docs/fal_strategy_guide.md)
- **Latest Pre-Season Summary (Markdown):** [`data/latest_summary.md`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/latest_summary.md)
- **Latest Pre-Season Summary (JSON):** [`data/latest_summary.json`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/latest_summary.json)
- **Daily Gemini Scheduled Action Prompt:** [`docs/gemini_scheduled_prompt.md`](docs/gemini_scheduled_prompt.md)

## Repository Layout

```text
.
├── .github/workflows/
│   └── update_mal_data.yml        # Twice-daily cron (01:17 & 13:17 UTC) + manual dispatch
├── data/
│   ├── fal_official_overrides.json # Optional overrides once official Dec 14 registration opens
│   ├── latest_summary.json         # Structured latest snapshot, growth & watchlist JSON
│   ├── latest_summary.md           # Compact AI-readable leaderboard, velocity & watchlists
│   ├── relations_cache.json        # 7-day cached MAL Prequel relations (minimizes API calls)
│   └── winter_2027_history.csv     # Append-only timestamped snapshot log
├── docs/
│   ├── fal_strategy_guide.md       # Distilled Moozooh FAL pre-season & in-season heuristics
│   ├── gemini_scheduled_prompt.md  # Ready-to-paste daily Gemini Scheduled Action prompt
│   └── winter_2027_rules.md        # Archived Winter 2027 FAL dates, scoring & eligibility rules
├── scripts/
│   ├── build_summary.py            # Generates latest_summary.md & latest_summary.json
│   └── fetch_mal_stats.py          # Jikan v4 fetcher with rate-limiting & retry/backoff
└── requirements.txt
```

## Local Usage

```bash
pip install -r requirements.txt
python scripts/fetch_mal_stats.py
python scripts/build_summary.py
```

### Updating Official Registration Overrides (After Dec 14, 2026)
Once MAL's Winter 2027 registration page opens on **December 14, 2026 at 01:00 GMT**, you can optionally populate `data/fal_official_overrides.json` with confirmed ONA inclusions (`official_eligible_mal_ids`), exclusions (`official_ineligible_mal_ids`), or any late restricted-pool titles (`restricted_pool_mal_ids`) without editing Python code.

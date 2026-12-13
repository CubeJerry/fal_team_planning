#!/usr/bin/env python3
"""Shared multi-season configuration, path layout, and FAL calendar helpers."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = REPO_ROOT / "config" / "seasons.json"
DATA_ROOT = REPO_ROOT / "data"

DEFAULT_API_BASE_URL = "https://api.tenrai.org/v1"
VALID_SEASONS = ("winter", "spring", "summer", "fall")
SEASON_START_MONTH = {"winter": 1, "spring": 4, "summer": 7, "fall": 10}
SEASON_SLUG_RE = re.compile(r"^(winter|spring|summer|fall)_(\d{4})$", re.IGNORECASE)


@dataclass(frozen=True)
class SeasonConfig:
    slug: str
    year: int
    season: str
    display_name: str
    enabled: bool
    registration_opens_utc: str
    registration_closes_utc: str
    week_1_cutoff_date: str
    week_2_cutoff_date: str
    week_5_dq_cutoff_date: str
    game_ends_utc: str
    earliest_new_air_date: str
    ace_threshold: int
    dates_estimated: bool
    rules_doc: str | None = None
    explicit_blacklist: list[dict[str, Any]] = field(default_factory=list)

    @property
    def data_dir(self) -> Path:
        return DATA_ROOT / self.slug

    @property
    def history_csv(self) -> Path:
        return self.data_dir / "history.csv"

    @property
    def daily_growth_csv(self) -> Path:
        return self.data_dir / "daily_growth.csv"

    @property
    def latest_summary_md(self) -> Path:
        return self.data_dir / "latest_summary.md"

    @property
    def latest_summary_json(self) -> Path:
        return self.data_dir / "latest_summary.json"

    @property
    def relations_cache_json(self) -> Path:
        return self.data_dir / "relations_cache.json"

    @property
    def overrides_json(self) -> Path:
        return self.data_dir / "fal_official_overrides.json"


def load_raw_config(path: Path = CONFIG_PATH) -> dict[str, Any]:
    if not path.exists():
        return {
            "tracking_enabled": True,
            "default_season": "winter_2027",
            "api_base_url": DEFAULT_API_BASE_URL,
            "seasons": {},
        }
    return json.loads(path.read_text(encoding="utf-8"))


def parse_season_slug(slug: str) -> tuple[str, int]:
    cleaned = slug.strip().lower().replace("-", "_").replace(" ", "_")
    match = SEASON_SLUG_RE.match(cleaned)
    if not match:
        raise ValueError(
            f"Invalid season slug '{slug}'. Expected format '<season>_<year>', e.g. 'winter_2027' or 'summer_2027'."
        )
    return match.group(1), int(match.group(2))


def _first_sunday_of_month(year: int, month: int) -> date:
    first = date(year, month, 1)
    # Python weekday(): Monday=0 ... Sunday=6
    offset = (6 - first.weekday()) % 7
    return first + timedelta(days=offset)


def _estimate_fal_dates(season: str, year: int) -> dict[str, Any]:
    """Estimate standard FAL 13-week schedule (Sunday 22:00 GMT cutoffs) when official dates are TBA."""
    start_month = SEASON_START_MONTH[season]
    reg_close_day = _first_sunday_of_month(year, start_month)
    reg_open_day = reg_close_day - timedelta(days=20)
    week_1_day = reg_close_day + timedelta(days=7)
    week_2_day = reg_close_day + timedelta(days=14)
    week_5_day = reg_close_day + timedelta(days=35)
    game_end_day = reg_close_day + timedelta(days=91)  # 13 weeks

    prev_month_year = year - 1 if start_month == 1 else year
    prev_month = 12 if start_month == 1 else start_month - 1
    earliest_new = date(prev_month_year, prev_month, 1)

    return {
        "registration_opens_utc": f"{reg_open_day.isoformat()}T01:00:00Z",
        "registration_closes_utc": f"{reg_close_day.isoformat()}T22:00:00Z",
        "week_1_cutoff_date": week_1_day.isoformat(),
        "week_2_cutoff_date": week_2_day.isoformat(),
        "week_5_dq_cutoff_date": week_5_day.isoformat(),
        "game_ends_utc": f"{game_end_day.isoformat()}T22:00:00Z",
        "earliest_new_air_date": earliest_new.isoformat(),
        "ace_threshold": 55_000,
    }


def resolve_season_config(slug: str | None = None, config_path: Path = CONFIG_PATH) -> SeasonConfig:
    """Resolve a SeasonConfig from config/seasons.json, auto-estimating defaults for new seasons."""
    raw = load_raw_config(config_path)
    target_slug = (slug or raw.get("default_season") or "winter_2027").strip().lower().replace("-", "_")
    season_name, year = parse_season_slug(target_slug)
    canonical_slug = f"{season_name}_{year}"

    entry = dict((raw.get("seasons") or {}).get(canonical_slug) or {})
    estimated = _estimate_fal_dates(season_name, year)
    has_official_dates = all(
        k in entry for k in ("registration_closes_utc", "week_1_cutoff_date", "week_2_cutoff_date")
    )

    return SeasonConfig(
        slug=canonical_slug,
        year=int(entry.get("year", year)),
        season=str(entry.get("season", season_name)).lower(),
        display_name=str(entry.get("display_name") or f"{season_name.capitalize()} {year}"),
        enabled=bool(entry.get("enabled", False)),
        registration_opens_utc=str(entry.get("registration_opens_utc") or estimated["registration_opens_utc"]),
        registration_closes_utc=str(entry.get("registration_closes_utc") or estimated["registration_closes_utc"]),
        week_1_cutoff_date=str(entry.get("week_1_cutoff_date") or estimated["week_1_cutoff_date"]),
        week_2_cutoff_date=str(entry.get("week_2_cutoff_date") or estimated["week_2_cutoff_date"]),
        week_5_dq_cutoff_date=str(entry.get("week_5_dq_cutoff_date") or estimated["week_5_dq_cutoff_date"]),
        game_ends_utc=str(entry.get("game_ends_utc") or estimated["game_ends_utc"]),
        earliest_new_air_date=str(entry.get("earliest_new_air_date") or estimated["earliest_new_air_date"]),
        ace_threshold=int(entry.get("ace_threshold") or estimated["ace_threshold"]),
        dates_estimated=not has_official_dates,
        rules_doc=entry.get("rules_doc"),
        explicit_blacklist=list(entry.get("explicit_blacklist") or []),
    )


def get_enabled_seasons(config_path: Path = CONFIG_PATH) -> tuple[bool, list[SeasonConfig]]:
    """Return (global_tracking_enabled, list_of_enabled_season_configs)."""
    raw = load_raw_config(config_path)
    global_enabled = bool(raw.get("tracking_enabled", True))
    seasons: list[SeasonConfig] = []
    for slug, entry in (raw.get("seasons") or {}).items():
        if isinstance(entry, dict) and entry.get("enabled"):
            seasons.append(resolve_season_config(slug, config_path=config_path))
    return global_enabled, seasons


def get_default_api_base_url(config_path: Path = CONFIG_PATH) -> str:
    raw = load_raw_config(config_path)
    return str(raw.get("api_base_url") or DEFAULT_API_BASE_URL).rstrip("/")


def ensure_season_overrides_template(season_cfg: SeasonConfig) -> Path:
    """Create an empty overrides template in data/<season>/fal_official_overrides.json if absent."""
    path = season_cfg.overrides_json
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        template = {
            "_comment": (
                f"Optional manual overrides for {season_cfg.display_name} FAL registration. "
                "Populate after official FAL registration opens to lock in confirmed ONA inclusions, exclusions, or restricted-pool IDs."
            ),
            "official_eligible_mal_ids": [],
            "official_ineligible_mal_ids": [],
            "restricted_pool_mal_ids": [],
            "notes_by_mal_id": {},
        }
        path.write_text(json.dumps(template, indent=2) + "\n", encoding="utf-8")
    return path


def parse_utc(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(timezone.utc)


if __name__ == "__main__":
    # Helper CLI for GitHub Actions to inspect enabled seasons cleanly
    import argparse

    parser = argparse.ArgumentParser(description="Inspect FAL season tracking config.")
    parser.add_argument("--list-enabled", action="store_true", help="Print enabled season slugs (one per line)")
    parser.add_argument("--check-enabled", action="store_true", help="Print 'true' or 'false' for global tracking switch")
    parser.add_argument("--season", type=str, default=None, help="Print resolved JSON config for a season slug")
    args = parser.parse_args()

    if args.check_enabled:
        global_on, enabled_list = get_enabled_seasons()
        print("true" if (global_on and len(enabled_list) > 0) else "false")
    elif args.list_enabled:
        global_on, enabled_list = get_enabled_seasons()
        if global_on:
            for s in enabled_list:
                print(s.slug)
    elif args.season:
        cfg = resolve_season_config(args.season)
        print(json.dumps(cfg.__dict__, indent=2, default=str))
    else:
        raw = load_raw_config()
        print(json.dumps(raw, indent=2))

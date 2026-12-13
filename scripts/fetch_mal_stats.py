#!/usr/bin/env python3
"""Fetch MyAnimeList seasonal anime stats via Jikan-v4-compatible REST API for FAL tracking.

Note on API endpoint:
  The public Jikan v4 host (https://api.jikan.moe/v4) was discontinued on October 1, 2026.
  By default this script targets its free, authless, Jikan-v4-schema-compatible successor
  Tenrai API (https://api.tenrai.org/v1), and remains 100% compatible with any self-hosted
  Jikan v4 instance via --base-url or MAL_API_BASE_URL.

Normalized multi-season storage under data/<season_slug>/:
  - shows.csv   : 1 row per mal_id with static/latest metadata (upserted in place)
  - history.csv : slim append-only longitudinal stats log (~75% smaller than denormalized CSV)
"""

from __future__ import annotations

import argparse
import csv
import json
import logging
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable

try:
    import requests
except ImportError:  # Allows running unit tests in minimal offline environments
    requests = None  # type: ignore[assignment]

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from season_config import (  # noqa: E402
    CONFIG_PATH,
    SeasonConfig,
    ensure_season_overrides_template,
    get_default_api_base_url,
    get_enabled_seasons,
    resolve_season_config,
)

INELIGIBLE_TYPES = {"OVA", "Movie", "Special", "TV Special", "Music", "CM", "PV"}

SHOWS_COLUMNS = [
    "mal_id",
    "title",
    "title_english",
    "mal_url",
    "type",
    "source",
    "studios",
    "duration",
    "is_sequel",
    "latest_episodes",
    "latest_aired_from",
    "latest_fal_premiere_week",
    "fal_eligible",
    "eligibility_note",
    "first_seen_utc",
    "last_seen_utc",
]

HISTORY_COLUMNS = [
    "timestamp_utc",
    "mal_id",
    "episodes",
    "aired_from",
    "fal_premiere_week",
    "fal_eligible",
    "members",
    "plan_to_watch",
    "watching",
    "completed",
    "on_hold",
    "dropped",
    "favorites",
    "fav_to_ptw_ratio",
    "score",
    "scored_by",
]

# Alias preserved for clarity
CSV_COLUMNS = HISTORY_COLUMNS

SEQUEL_TITLE_PATTERNS = [
    re.compile(r"\bseason\s+[2-9]\d*\b", re.IGNORECASE),
    re.compile(r"\b(?:2nd|3rd|[4-9]th|\d+th)\s+season\b", re.IGNORECASE),
    re.compile(r"\b(?:part|cour)\s+[2-9]\b", re.IGNORECASE),
    re.compile(r"\b(?:2nd|3rd|[4-9]th)\s+cour\b", re.IGNORECASE),
    re.compile(r"\bfinal\s+season\b", re.IGNORECASE),
    re.compile(r"\bs[2-9]\b", re.IGNORECASE),
    re.compile(r"(?:^|[\s:])(?:II|III|IV|V|VI)(?:$|[\s:\-–])"),
    re.compile(
        r"(?<!\bno\.)(?<!\bno)(?<!\bvol\.)(?<!\bcode)(?<!\bunit)(?<!\btype)(?<!\bclass)(?<!\barea)(?<!\broom)(?<!\blevel)\s+[2-9](?:$|:)",
        re.IGNORECASE,
    ),
    re.compile(r"第[2-9]期|[2-9]期|続編|最終章"),
]

RELATIONS_CACHE_TTL_DAYS = 7

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%SZ",
)
logger = logging.getLogger("fetch_mal_stats")


class MalAPIError(RuntimeError):
    """Raised when the MAL/Jikan/Tenrai REST API fails after exhausting retries."""


JikanAPIError = MalAPIError


class JikanClient:
    """Rate-limited Jikan v4 / Tenrai v1 HTTP client with exponential backoff."""

    def __init__(
        self,
        base_url: str | None = None,
        min_delay: float = 1.1,
        max_retries: int = 5,
        timeout: float = 25.0,
        http_get: Callable[[str, dict[str, Any] | None, float], tuple[int, dict[str, str], str]] | None = None,
    ) -> None:
        resolved_base = base_url or os.environ.get("MAL_API_BASE_URL") or get_default_api_base_url()
        self.base_url = resolved_base.rstrip("/")
        self.min_delay = min_delay
        self.max_retries = max_retries
        self.timeout = timeout
        self._last_request_monotonic: float | None = None
        self._http_get = http_get
        self._session = requests.Session() if (requests is not None and http_get is None) else None
        if self._session is not None:
            self._session.headers.update(
                {
                    "Accept": "application/json",
                    "User-Agent": "CubeJerry-FAL-Tracker/2.1 (+https://github.com/CubeJerry/fal_team_planning)",
                }
            )

    def _sleep_for_rate_limit(self) -> None:
        if self._last_request_monotonic is None:
            return
        elapsed = time.monotonic() - self._last_request_monotonic
        remaining = self.min_delay - elapsed
        if remaining > 0:
            time.sleep(remaining)

    def _raw_get(self, url: str, params: dict[str, Any] | None = None) -> tuple[int, dict[str, str], str]:
        if self._http_get is not None:
            return self._http_get(url, params, self.timeout)

        if self._session is not None:
            resp = self._session.get(url, params=params, timeout=self.timeout)
            return resp.status_code, dict(resp.headers), resp.text

        full_url = url
        if params:
            query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
            full_url = f"{url}?{query}"
        req = urllib.request.Request(
            full_url,
            headers={
                "Accept": "application/json",
                "User-Agent": "CubeJerry-FAL-Tracker/2.1",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return resp.status, dict(resp.headers.items()), resp.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            return exc.code, dict(exc.headers.items()), body

    def get_json(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self.base_url}/{path.lstrip('/')}"
        last_error: str | None = None

        for attempt in range(self.max_retries + 1):
            self._sleep_for_rate_limit()
            self._last_request_monotonic = time.monotonic()
            try:
                status, headers, body = self._raw_get(url, params=params)
            except Exception as exc:  # noqa: BLE001
                last_error = f"Request error ({type(exc).__name__}): {exc}"
                if attempt < self.max_retries:
                    backoff = min(32.0, 2.0 ** (attempt + 1))
                    logger.warning(
                        "%s on %s; retrying in %.1fs (%d/%d)",
                        last_error,
                        path,
                        backoff,
                        attempt + 1,
                        self.max_retries,
                    )
                    time.sleep(backoff)
                    continue
                raise MalAPIError(f"Failed GET {path}: {last_error}") from exc

            if status == 200:
                try:
                    return json.loads(body)
                except json.JSONDecodeError as exc:
                    last_error = f"Invalid JSON response: {exc}"
                    if attempt < self.max_retries:
                        backoff = min(32.0, 2.0 ** (attempt + 1))
                        logger.warning("%s on %s; retrying in %.1fs", last_error, path, backoff)
                        time.sleep(backoff)
                        continue
                    raise MalAPIError(f"Invalid JSON on {path}: {exc}") from exc

            if status == 429 or 500 <= status < 600:
                retry_after_raw = headers.get("Retry-After") or headers.get("retry-after")
                backoff = min(60.0, 2.0 ** (attempt + 1))
                if retry_after_raw:
                    try:
                        backoff = max(backoff, float(retry_after_raw))
                    except ValueError:
                        pass
                last_error = f"HTTP {status}: {body[:200]}"
                if attempt < self.max_retries:
                    logger.warning(
                        "HTTP %d on %s; backing off %.1fs (attempt %d/%d)",
                        status,
                        path,
                        backoff,
                        attempt + 1,
                        self.max_retries,
                    )
                    time.sleep(backoff)
                    continue
                raise MalAPIError(f"Exhausted retries on {path}: {last_error}")

            raise MalAPIError(f"Non-retryable HTTP {status} on {path}: {body[:300]}")

        raise MalAPIError(f"Failed GET {path}: {last_error}")


def load_overrides(path: Path) -> dict[str, Any]:
    """Load optional manual FAL registration overrides if present."""
    default = {
        "official_eligible_mal_ids": [],
        "official_ineligible_mal_ids": [],
        "restricted_pool_mal_ids": [],
        "notes_by_mal_id": {},
    }
    if not path.exists():
        return default
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        for key, fallback in default.items():
            raw.setdefault(key, fallback)
        return raw
    except Exception as exc:  # noqa: BLE001
        logger.warning("Could not parse overrides file %s: %s", path, exc)
        return default


def load_relations_cache(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        logger.warning("Could not read relations cache %s: %s", path, exc)
        return {}


def save_relations_cache(cache: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cache, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def parse_duration_minutes(duration: str | None) -> int | None:
    """Parse duration strings like '24 min per ep' or '1 hr 10 min' into minutes."""
    if not duration or "unknown" in duration.lower():
        return None
    hours = 0
    minutes = 0
    hr_match = re.search(r"(\d+)\s*hr", duration, re.IGNORECASE)
    min_match = re.search(r"(\d+)\s*min", duration, re.IGNORECASE)
    sec_match = re.search(r"(\d+)\s*sec", duration, re.IGNORECASE)
    if hr_match:
        hours = int(hr_match.group(1))
    if min_match:
        minutes = int(min_match.group(1))
    total = hours * 60 + minutes
    if total > 0:
        return total
    if sec_match:
        return 1
    return None


def extract_aired_from_iso(anime: dict[str, Any]) -> str:
    """Extract YYYY-MM-DD ONLY if MAL has confirmed the exact day (not a placeholder Jan 1)."""
    aired = anime.get("aired") or {}
    prop_from = (aired.get("prop") or {}).get("from") or {}
    year = prop_from.get("year")
    month = prop_from.get("month")
    day = prop_from.get("day")

    if year and month and day:
        try:
            dt = datetime(int(year), int(month), int(day))
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            return ""

    aired_str = str(aired.get("string") or "")
    aired_from_raw = aired.get("from")
    if aired_from_raw and re.search(r"[A-Za-z]{3}\s+\d{1,2},\s+\d{4}", aired_str):
        return str(aired_from_raw)[:10]

    return ""


def compute_fal_premiere_week(aired_from: str, season_cfg: SeasonConfig) -> str:
    """Map ISO broadcast premiere date to the target season's FAL week bucket."""
    if not aired_from:
        return "TBA"
    if aired_from <= season_cfg.week_1_cutoff_date:
        return "Week 1"
    if aired_from <= season_cfg.week_2_cutoff_date:
        return "Week 2"
    return "Week 3+"


def _collect_all_titles(anime: dict[str, Any]) -> list[str]:
    titles: list[str] = []
    for key in ("title", "title_english", "title_japanese"):
        val = anime.get(key)
        if val:
            titles.append(str(val))
    for item in anime.get("titles") or []:
        t = item.get("title")
        if t:
            titles.append(str(t))
    for syn in anime.get("title_synonyms") or []:
        if syn:
            titles.append(str(syn))
    return titles


def match_explicit_blacklist(anime: dict[str, Any], season_cfg: SeasonConfig) -> str | None:
    """Return canonical blacklisted label if anime matches the season's FAL blacklist."""
    mal_id = int(anime["mal_id"])
    combined_titles = [t.lower() for t in _collect_all_titles(anime)]
    for rule in season_cfg.explicit_blacklist:
        label = str(rule.get("label") or "Blacklisted")
        rule_id = rule.get("mal_id")
        if rule_id is not None and int(rule_id) == mal_id:
            return label
        required_substrings = [str(s).lower() for s in (rule.get("match_all") or [])]
        if required_substrings:
            for t in combined_titles:
                if all(sub in t for sub in required_substrings):
                    return label
    return None


def infer_is_sequel_from_titles(anime: dict[str, Any]) -> bool:
    """Heuristic fallback to detect sequels from canonical/English/Japanese titles."""
    for title in _collect_all_titles(anime):
        cleaned = re.sub(r"\bworld\s+war\s+ii\b", "", title, flags=re.IGNORECASE)
        for pattern in SEQUEL_TITLE_PATTERNS:
            if pattern.search(cleaned):
                return True
    return False


def evaluate_fal_eligibility(
    anime: dict[str, Any],
    aired_from: str,
    season_cfg: SeasonConfig,
    overrides: dict[str, Any],
) -> tuple[bool, bool, str]:
    """Evaluate FAL eligibility for the given season.

    Returns:
        (fal_eligible, should_fetch_stats, eligibility_note)
    """
    mal_id = int(anime["mal_id"])
    anime_type = str(anime.get("type") or "Unknown").strip()
    rating = str(anime.get("rating") or "")
    duration_str = str(anime.get("duration") or "")
    duration_min = parse_duration_minutes(duration_str)
    episodes = anime.get("episodes")

    eligible_override_ids = {int(x) for x in overrides.get("official_eligible_mal_ids", [])}
    ineligible_override_ids = {int(x) for x in overrides.get("official_ineligible_mal_ids", [])}
    restricted_ids = {int(x) for x in overrides.get("restricted_pool_mal_ids", [])}
    custom_note = overrides.get("notes_by_mal_id", {}).get(str(mal_id), "")

    if mal_id in ineligible_override_ids:
        note = custom_note or f"Ineligible: Excluded on official {season_cfg.display_name} FAL registration list"
        return False, False, note

    if mal_id in eligible_override_ids:
        parts = ["Eligible (Verified on official FAL list)"]
        if mal_id in restricted_ids:
            parts.append("Restricted Pool")
        if custom_note:
            parts.append(custom_note)
        return True, True, "; ".join(parts)

    blacklisted = match_explicit_blacklist(anime, season_cfg)
    if blacklisted:
        return (
            False,
            False,
            f"Ineligible: Explicitly blacklisted on {season_cfg.display_name} FAL rules ({blacklisted})",
        )

    genres = {str(g.get("name", "")).lower() for g in (anime.get("genres") or [])}
    if "rx - hentai" in rating.lower() or "hentai" in genres:
        return False, False, "Ineligible: Rx/Hentai rating"

    if anime_type in INELIGIBLE_TYPES:
        return False, False, f"Ineligible: Format '{anime_type}' excluded by FAL rules"

    if aired_from and aired_from < season_cfg.earliest_new_air_date:
        return (
            False,
            False,
            f"Ineligible: Continuing series started prior to {season_cfg.display_name} ({aired_from})",
        )

    if aired_from and aired_from > season_cfg.week_5_dq_cutoff_date:
        return (
            False,
            True,
            f"Borderline/DQ Risk: Premieres after Week 5 cutoff {season_cfg.week_5_dq_cutoff_date} ({aired_from})",
        )

    if anime_type == "ONA":
        if duration_min is not None and duration_min < 15:
            return False, False, f"Ineligible (Short ONA): {duration_str}"
        if episodes is not None and int(episodes) == 1:
            return False, False, "Ineligible (Single-episode ONA)"
        return (
            False,
            True,
            f"Borderline (ONA): Only some ONAs are eligible in {season_cfg.display_name} — verify on FAL registration page",
        )

    if anime_type == "TV":
        if duration_min is not None and duration_min < 15:
            return (
                False,
                True,
                f"Borderline (Short TV): Runtime {duration_str} (<15 min) — verify FAL eligibility",
            )
        caveats: list[str] = []
        if mal_id in restricted_ids:
            caveats.append("Restricted Pool")
        if duration_min is not None and duration_min < 20:
            caveats.append(f"short runtime {duration_str} (<20 min)")
        if episodes is not None and int(episodes) < 10:
            caveats.append(f"low episode count ({episodes} eps < 10)")
        if custom_note:
            caveats.append(custom_note)

        if caveats:
            return True, True, f"Eligible (Borderline: {'; '.join(caveats)})"
        return True, True, "Eligible"

    return False, True, f"Borderline (Unrecognized format '{anime_type}'): verify on FAL registration page"


def fetch_season_anime(client: JikanClient, year: int, season: str) -> list[dict[str, Any]]:
    """Fetch all paginated entries from GET /seasons/{year}/{season}."""
    all_entries: list[dict[str, Any]] = []
    seen_ids: set[int] = set()
    page = 1

    while True:
        logger.info("Fetching %s/seasons/%d/%s page %d ...", client.base_url, year, season, page)
        payload = client.get_json(f"/seasons/{year}/{season}", params={"page": page})
        entries = payload.get("data") or []
        pagination = payload.get("pagination") or {}

        added = 0
        for item in entries:
            mal_id = item.get("mal_id")
            if mal_id is None or int(mal_id) in seen_ids:
                continue
            seen_ids.add(int(mal_id))
            all_entries.append(item)
            added += 1

        logger.info(
            "Page %d: received %d entries (%d unique new; total=%d)",
            page,
            len(entries),
            added,
            len(all_entries),
        )

        if not pagination.get("has_next_page", False) or not entries:
            break
        page += 1
        if page > 50:
            logger.warning("Stopping pagination after 50 pages safety cap.")
            break

    return all_entries


def resolve_is_sequel(
    client: JikanClient,
    anime: dict[str, Any],
    relations_cache: dict[str, Any],
    now_utc: datetime,
    fetch_relations: bool = True,
) -> bool:
    """Determine sequel status using cached MAL Prequel relations + title heuristics."""
    mal_id_str = str(anime["mal_id"])
    title_flag = infer_is_sequel_from_titles(anime)

    if not fetch_relations:
        return title_flag

    cached = relations_cache.get(mal_id_str)
    use_cached = False
    if isinstance(cached, dict) and cached.get("checked_at"):
        try:
            checked_at = datetime.fromisoformat(cached["checked_at"].replace("Z", "+00:00"))
            if now_utc - checked_at < timedelta(days=RELATIONS_CACHE_TTL_DAYS):
                use_cached = True
        except ValueError:
            use_cached = False

    if use_cached:
        return bool(cached.get("has_prequel", False)) or title_flag

    try:
        rel_payload = client.get_json(f"/anime/{mal_id_str}/relations")
        rel_data = rel_payload.get("data") or []
        prequels: list[dict[str, Any]] = []
        for group in rel_data:
            if str(group.get("relation", "")).lower() == "prequel":
                for entry in group.get("entry") or []:
                    if str(entry.get("type", "")).lower() == "anime":
                        prequels.append(
                            {
                                "mal_id": entry.get("mal_id"),
                                "name": entry.get("name"),
                            }
                        )
        has_prequel = len(prequels) > 0
        relations_cache[mal_id_str] = {
            "has_prequel": has_prequel,
            "prequels": prequels,
            "checked_at": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        }
        return has_prequel or title_flag
    except MalAPIError as exc:
        logger.warning("Relations fetch failed for mal_id=%s (%s); using title heuristic.", mal_id_str, exc)
        return title_flag


def build_snapshot_records(
    client: JikanClient,
    season_entries: list[dict[str, Any]],
    season_cfg: SeasonConfig,
    timestamp_utc: str,
    now_utc: datetime,
    overrides: dict[str, Any],
    relations_cache: dict[str, Any],
    fetch_relations: bool = True,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Build normalized (show_rows, history_rows) for all season entries."""
    show_rows: list[dict[str, Any]] = []
    history_rows: list[dict[str, Any]] = []

    sorted_entries = sorted(
        season_entries,
        key=lambda x: int(x.get("members") or 0),
        reverse=True,
    )

    stats_targets = 0
    stats_fetched = 0
    stats_failed = 0

    for idx, anime in enumerate(sorted_entries, start=1):
        mal_id = int(anime["mal_id"])
        title = str(anime.get("title") or "").strip()
        title_english = str(anime.get("title_english") or "").strip()
        mal_url = str(anime.get("url") or f"https://myanimelist.net/anime/{mal_id}").strip()
        anime_type = str(anime.get("type") or "").strip()
        source = str(anime.get("source") or "").strip()
        studios = "; ".join(
            str(s.get("name")).strip()
            for s in (anime.get("studios") or [])
            if s.get("name")
        )
        duration = str(anime.get("duration") or "").strip()
        episodes = anime.get("episodes")
        episodes_val: int | str = int(episodes) if (episodes is not None and int(episodes) > 0) else ""

        aired_from = extract_aired_from_iso(anime)
        fal_premiere_week = compute_fal_premiere_week(aired_from, season_cfg)
        fal_eligible, should_fetch_stats, eligibility_note = evaluate_fal_eligibility(
            anime, aired_from, season_cfg, overrides
        )

        members = anime.get("members")
        favorites = anime.get("favorites")
        score = anime.get("score")
        scored_by = anime.get("scored_by")

        plan_to_watch: int | str = ""
        watching: int | str = ""
        completed: int | str = ""
        on_hold: int | str = ""
        dropped: int | str = ""

        if should_fetch_stats:
            stats_targets += 1
            logger.info(
                "[%s %d/%d] Fetching stats for mal_id=%d (%s) [%s]",
                season_cfg.slug,
                idx,
                len(sorted_entries),
                mal_id,
                title,
                "ELIGIBLE" if fal_eligible else "BORDERLINE",
            )
            try:
                stats_payload = client.get_json(f"/anime/{mal_id}/statistics")
                stats_data = stats_payload.get("data") or {}
                plan_to_watch = int(stats_data.get("plan_to_watch", 0))
                watching = int(stats_data.get("watching", 0))
                completed = int(stats_data.get("completed", 0))
                on_hold = int(stats_data.get("on_hold", 0))
                dropped = int(stats_data.get("dropped", 0))
                stats_fetched += 1
            except MalAPIError as exc:
                stats_failed += 1
                logger.warning("Statistics fetch failed for mal_id=%d (%s): %s", mal_id, title, exc)

            is_sequel = resolve_is_sequel(
                client,
                anime,
                relations_cache,
                now_utc,
                fetch_relations=fetch_relations,
            )
        else:
            is_sequel = infer_is_sequel_from_titles(anime)

        fav_to_ptw_ratio: str = ""
        if isinstance(plan_to_watch, int) and plan_to_watch > 0 and favorites is not None:
            fav_to_ptw_ratio = f"{int(favorites) / plan_to_watch:.6f}"

        score_val: str = ""
        if score is not None and float(score) > 0:
            score_val = f"{float(score):.2f}"

        scored_by_val: int | str = ""
        if scored_by is not None and int(scored_by) > 0:
            scored_by_val = int(scored_by)

        show_rows.append(
            {
                "mal_id": mal_id,
                "title": title,
                "title_english": title_english,
                "mal_url": mal_url,
                "type": anime_type,
                "source": source,
                "studios": studios,
                "duration": duration,
                "is_sequel": str(bool(is_sequel)),
                "latest_episodes": episodes_val,
                "latest_aired_from": aired_from,
                "latest_fal_premiere_week": fal_premiere_week,
                "fal_eligible": str(bool(fal_eligible)),
                "eligibility_note": eligibility_note,
                "first_seen_utc": timestamp_utc,
                "last_seen_utc": timestamp_utc,
            }
        )

        history_rows.append(
            {
                "timestamp_utc": timestamp_utc,
                "mal_id": mal_id,
                "episodes": episodes_val,
                "aired_from": aired_from,
                "fal_premiere_week": fal_premiere_week,
                "fal_eligible": str(bool(fal_eligible)),
                "members": int(members) if members is not None else "",
                "plan_to_watch": plan_to_watch,
                "watching": watching,
                "completed": completed,
                "on_hold": on_hold,
                "dropped": dropped,
                "favorites": int(favorites) if favorites is not None else "",
                "fav_to_ptw_ratio": fav_to_ptw_ratio,
                "score": score_val,
                "scored_by": scored_by_val,
            }
        )

    logger.info(
        "[%s] Built %d normalized records (stats fetched=%d/%d, stats failed=%d).",
        season_cfg.slug,
        len(history_rows),
        stats_fetched,
        stats_targets,
        stats_failed,
    )
    return show_rows, history_rows


def upsert_shows_csv(show_rows: list[dict[str, Any]], shows_path: Path) -> None:
    """Upsert metadata rows into shows.csv (preserving first_seen_utc and shows previously seen)."""
    shows_path.parent.mkdir(parents=True, exist_ok=True)
    existing: dict[int, dict[str, Any]] = {}

    if shows_path.exists() and shows_path.stat().st_size > 0:
        with shows_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                mid = row.get("mal_id")
                if mid:
                    existing[int(mid)] = dict(row)

    for row in show_rows:
        mid = int(row["mal_id"])
        prev = existing.get(mid)
        merged = dict(row)
        if prev and prev.get("first_seen_utc"):
            merged["first_seen_utc"] = prev["first_seen_utc"]
        existing[mid] = merged

    ordered = [existing[mid] for mid in sorted(existing.keys())]
    with shows_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=SHOWS_COLUMNS)
        writer.writeheader()
        writer.writerows(ordered)


def append_history_csv(history_rows: list[dict[str, Any]], csv_path: Path) -> None:
    """Append slim snapshot rows to append-only history.csv (never overwrites or prunes old data)."""
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = csv_path.exists() and csv_path.stat().st_size > 0

    if file_exists:
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            existing_header = next(reader, None)
        if existing_header and existing_header != HISTORY_COLUMNS:
            raise RuntimeError(
                f"Existing CSV header mismatch in {csv_path}: expected {HISTORY_COLUMNS}, found {existing_header}"
            )

    with csv_path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HISTORY_COLUMNS)
        if not file_exists:
            writer.writeheader()
        writer.writerows(history_rows)


# Backwards-compatible alias
append_rows_to_csv = append_history_csv


def run_for_season(
    season_cfg: SeasonConfig,
    client: JikanClient,
    output_override: Path | None = None,
    shows_override: Path | None = None,
    fetch_relations: bool = True,
) -> int:
    now_utc = datetime.now(timezone.utc)
    timestamp_utc = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")

    ensure_season_overrides_template(season_cfg)
    overrides = load_overrides(season_cfg.overrides_json)
    relations_cache = load_relations_cache(season_cfg.relations_cache_json)

    try:
        season_entries = fetch_season_anime(client, year=season_cfg.year, season=season_cfg.season)
    except MalAPIError as exc:
        logger.error("[%s] Fatal error fetching season list: %s", season_cfg.slug, exc)
        return 1

    if not season_entries:
        logger.error(
            "[%s] API returned 0 entries for %d %s; aborting without writing CSV.",
            season_cfg.slug,
            season_cfg.year,
            season_cfg.season,
        )
        return 1

    show_rows, history_rows = build_snapshot_records(
        client=client,
        season_entries=season_entries,
        season_cfg=season_cfg,
        timestamp_utc=timestamp_utc,
        now_utc=now_utc,
        overrides=overrides,
        relations_cache=relations_cache,
        fetch_relations=fetch_relations,
    )

    csv_path = output_override or season_cfg.history_csv
    shows_path = shows_override or (csv_path.parent / "shows.csv" if output_override else season_cfg.shows_csv)

    upsert_shows_csv(show_rows, shows_path=shows_path)
    append_history_csv(history_rows, csv_path=csv_path)
    if fetch_relations:
        save_relations_cache(relations_cache, season_cfg.relations_cache_json)

    logger.info(
        "[%s] Upserted %d shows in %s and appended %d rows at %s to %s",
        season_cfg.slug,
        len(show_rows),
        shows_path,
        len(history_rows),
        timestamp_utc,
        csv_path,
    )
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch seasonal MAL stats via Jikan-v4-compatible API (Tenrai v1 default)."
    )
    parser.add_argument(
        "--season",
        type=str,
        default=None,
        help="Season slug to fetch, e.g. 'winter_2027' or 'summer_2027'",
    )
    parser.add_argument(
        "--all-enabled",
        action="store_true",
        help="Fetch all active seasons from config/seasons.json (explicit enabled=true + auto-rollover seasons)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Run even if tracking_enabled=false in config/seasons.json",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional custom path to history.csv (single-season mode only)",
    )
    parser.add_argument(
        "--shows-output",
        type=Path,
        default=None,
        help="Optional custom path to shows.csv (single-season mode only)",
    )
    parser.add_argument(
        "--base-url",
        type=str,
        default=None,
        help="Override API base URL (default: MAL_API_BASE_URL or config/seasons.json api_base_url)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.1,
        help="Minimum delay in seconds between API requests (default: 1.1)",
    )
    parser.add_argument(
        "--skip-relations",
        action="store_true",
        help="Skip /anime/{id}/relations lookups and use title-only sequel inference",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    client = JikanClient(base_url=args.base_url, min_delay=args.delay)

    if args.all_enabled:
        global_enabled, enabled_seasons = get_enabled_seasons(CONFIG_PATH)
        if not global_enabled and not args.force:
            logger.info("Global tracking_enabled=false in %s; skipping fetch cleanly.", CONFIG_PATH)
            return 0
        if not enabled_seasons:
            logger.info("No active seasons in %s; nothing to fetch.", CONFIG_PATH)
            return 0

        exit_code = 0
        for scfg in enabled_seasons:
            rc = run_for_season(scfg, client, fetch_relations=not args.skip_relations)
            if rc != 0:
                exit_code = rc
        return exit_code

    season_cfg = resolve_season_config(args.season, config_path=CONFIG_PATH)
    return run_for_season(
        season_cfg,
        client,
        output_override=args.output,
        shows_override=args.shows_output,
        fetch_relations=not args.skip_relations,
    )


if __name__ == "__main__":
    sys.exit(main())

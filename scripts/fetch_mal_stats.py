#!/usr/bin/env python3
"""Fetch MyAnimeList Winter 2027 anime stats via Jikan API v4 for FAL tracking.

Collects all pages of GET /v4/seasons/2027/winter, evaluates each title against
the Winter 2027 Fantasy Anime League (FAL) eligibility rules documented in
docs/winter_2027_rules.md, fetches detailed list statistics via
GET /v4/anime/{mal_id}/statistics (and caches prequel relations via
GET /v4/anime/{mal_id}/relations), and appends a timestamped snapshot to
data/winter_2027_history.csv.
"""

from __future__ import annotations

import argparse
import csv
import json
import logging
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

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
HISTORY_CSV_PATH = DATA_DIR / "winter_2027_history.csv"
RELATIONS_CACHE_PATH = DATA_DIR / "relations_cache.json"
OVERRIDES_PATH = DATA_DIR / "fal_official_overrides.json"

JIKAN_BASE_URL = "https://api.jikan.moe/v4"
SEASON_YEAR = 2027
SEASON_NAME = "winter"

# Winter 2027 FAL calendar boundaries (from docs/winter_2027_rules.md; Sunday 22:00 GMT cutoffs)
SEASON_EARLIEST_NEW_AIR_DATE = "2026-12-01"  # Earlier dates indicate carryover/continuing anime
FAL_WEEK_1_CUTOFF_DATE = "2027-01-10"        # Week 1 points awarded: 2027-01-10 22:00 GMT
FAL_WEEK_2_CUTOFF_DATE = "2027-01-17"        # Week 2 points awarded: 2027-01-17 22:00 GMT
FAL_WEEK_5_DQ_CUTOFF_DATE = "2027-02-07"     # Unaired by Week 5 => disqualified

# Explicitly ineligible titles listed on https://fal.myanimelist.net/winter_2027/rules
# Stored as normalized lowercase substrings/patterns so slight MAL punctuation updates still match.
EXPLICIT_BLACKLIST_RULES: list[tuple[str, tuple[str, ...]]] = [
    (
        "Sekai Saikou no Ansatsusha, Isekai Kizoku ni Tensei suru Season 2",
        ("sekai saikou no ansatsusha", "2"),
    ),
    (
        "The World's Finest Assassin Gets Reincarnated in Another World as an Aristocrat Season 2",
        ("finest assassin", "season 2"),
    ),
    (
        "Mashle: Sanma Taisou Shinkakusha Saishuu Shiken-hen",
        ("mashle", "shinkakusha"),
    ),
    (
        "Mashle: Sanma Taisou Shinkakusha Saishuu Shiken-hen",
        ("mashle", "saishuu shiken"),
    ),
    (
        "Mashle Season 3",
        ("mashle", "3rd season"),
    ),
    (
        "Shangri-La Frontier: Kusoge Hunter, Kamige ni Idoman to su 3rd Season",
        ("shangri-la frontier", "3rd season"),
    ),
    (
        "Shangri-La Frontier Season 3",
        ("shangri-la frontier", "season 3"),
    ),
]

INELIGIBLE_TYPES = {"OVA", "Movie", "Special", "TV Special", "Music", "CM", "PV"}

CSV_COLUMNS = [
    "timestamp_utc",
    "mal_id",
    "title",
    "title_english",
    "mal_url",
    "type",
    "source",
    "studios",
    "duration",
    "is_sequel",
    "episodes",
    "aired_from",
    "fal_premiere_week",
    "fal_eligible",
    "eligibility_note",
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


class JikanAPIError(RuntimeError):
    """Raised when Jikan API fails after exhausting retries."""


class JikanClient:
    """Rate-limited Jikan API v4 HTTP client with exponential backoff."""

    def __init__(
        self,
        base_url: str = JIKAN_BASE_URL,
        min_delay: float = 1.1,
        max_retries: int = 5,
        timeout: float = 25.0,
        http_get: Callable[[str, dict[str, Any] | None, float], tuple[int, dict[str, str], str]] | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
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
                    "User-Agent": "CubeJerry-FAL-Winter2027-Tracker/1.0 (+https://github.com/CubeJerry/fal_team_planning)",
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

        # Minimal stdlib fallback when requests is not installed
        full_url = url
        if params:
            query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
            full_url = f"{url}?{query}"
        req = urllib.request.Request(
            full_url,
            headers={
                "Accept": "application/json",
                "User-Agent": "CubeJerry-FAL-Winter2027-Tracker/1.0",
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
            except Exception as exc:  # noqa: BLE001 - network errors should retry
                last_error = f"Request error ({type(exc).__name__}): {exc}"
                if attempt < self.max_retries:
                    backoff = min(32.0, 2.0 ** (attempt + 1))
                    logger.warning("%s on %s; retrying in %.1fs (%d/%d)", last_error, path, backoff, attempt + 1, self.max_retries)
                    time.sleep(backoff)
                    continue
                raise JikanAPIError(f"Failed GET {path}: {last_error}") from exc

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
                    raise JikanAPIError(f"Invalid JSON on {path}: {exc}") from exc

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
                raise JikanAPIError(f"Exhausted retries on {path}: {last_error}")

            raise JikanAPIError(f"Non-retryable HTTP {status} on {path}: {body[:300]}")

        raise JikanAPIError(f"Failed GET {path}: {last_error}")


def load_overrides(path: Path = OVERRIDES_PATH) -> dict[str, Any]:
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


def load_relations_cache(path: Path = RELATIONS_CACHE_PATH) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        logger.warning("Could not read relations cache %s: %s", path, exc)
        return {}


def save_relations_cache(cache: dict[str, Any], path: Path = RELATIONS_CACHE_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cache, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def parse_duration_minutes(duration: str | None) -> int | None:
    """Parse Jikan duration strings like '24 min per ep' or '1 hr 10 min' into minutes."""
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

    # Fallback: only trust aired.from if aired.string includes an explicit day number
    # (e.g., "Jan 8, 2027 to ?"), avoiding month-only placeholders like "Jan 2027 to ?".
    aired_str = str(aired.get("string") or "")
    aired_from_raw = aired.get("from")
    if aired_from_raw and re.search(r"[A-Za-z]{3}\s+\d{1,2},\s+\d{4}", aired_str):
        return str(aired_from_raw)[:10]

    return ""


def compute_fal_premiere_week(aired_from: str) -> str:
    """Map ISO broadcast premiere date to Winter 2027 FAL week bucket."""
    if not aired_from:
        return "TBA"
    if aired_from <= FAL_WEEK_1_CUTOFF_DATE:
        return "Week 1"
    if aired_from <= FAL_WEEK_2_CUTOFF_DATE:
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


def match_explicit_blacklist(anime: dict[str, Any]) -> str | None:
    """Return canonical blacklisted label if anime matches Winter 2027 rules blacklist."""
    combined_titles = [t.lower() for t in _collect_all_titles(anime)]
    for label, required_substrings in EXPLICIT_BLACKLIST_RULES:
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
    overrides: dict[str, Any],
) -> tuple[bool, bool, str]:
    """Evaluate Winter 2027 FAL eligibility.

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
        note = custom_note or "Ineligible: Excluded on official Winter 2027 FAL registration list"
        return False, False, note

    if mal_id in eligible_override_ids:
        parts = ["Eligible (Verified on official FAL list)"]
        if mal_id in restricted_ids:
            parts.append("Restricted Pool")
        if custom_note:
            parts.append(custom_note)
        return True, True, "; ".join(parts)

    # 1. Explicit Winter 2027 FAL blacklist
    blacklisted = match_explicit_blacklist(anime)
    if blacklisted:
        return False, False, f"Ineligible: Explicitly blacklisted on Winter 2027 FAL rules ({blacklisted})"

    # 2. Adult/Hentai filter
    genres = {str(g.get("name", "")).lower() for g in (anime.get("genres") or [])}
    if "rx - hentai" in rating.lower() or "hentai" in genres:
        return False, False, "Ineligible: Rx/Hentai rating"

    # 3. Format exclusions (OVA, Movie, Special, etc.)
    if anime_type in INELIGIBLE_TYPES:
        return False, False, f"Ineligible: Format '{anime_type}' excluded by FAL rules"

    # 4. Carryover / continuing anime filter
    if aired_from and aired_from < SEASON_EARLIEST_NEW_AIR_DATE:
        return False, False, f"Ineligible: Continuing series started prior to Winter 2027 ({aired_from})"

    # 5. Week 5 disqualification cutoff (must start airing by Feb 7, 2027)
    if aired_from and aired_from > FAL_WEEK_5_DQ_CUTOFF_DATE:
        return (
            False,
            True,
            f"Borderline/DQ Risk: Premieres after Week 5 cutoff {FAL_WEEK_5_DQ_CUTOFF_DATE} ({aired_from})",
        )

    # 6. ONAs: Winter 2027 rules explicitly state "only some ONAs are eligible"
    if anime_type == "ONA":
        if duration_min is not None and duration_min < 15:
            return False, False, f"Ineligible (Short ONA): {duration_str}"
        if episodes is not None and int(episodes) == 1:
            return False, False, "Ineligible (Single-episode ONA)"
        return (
            False,
            True,
            "Borderline (ONA): Only some ONAs are eligible in Winter 2027 — verify on FAL registration page",
        )

    # 7. TV series checks (handle short-form / low-episode caveats without silently dropping)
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

    # 8. Unknown / other format
    return False, True, f"Borderline (Unrecognized format '{anime_type}'): verify on FAL registration page"


def fetch_season_anime(client: JikanClient, year: int = SEASON_YEAR, season: str = SEASON_NAME) -> list[dict[str, Any]]:
    """Fetch all paginated entries from GET /v4/seasons/{year}/{season}."""
    all_entries: list[dict[str, Any]] = []
    seen_ids: set[int] = set()
    page = 1

    while True:
        logger.info("Fetching /seasons/%d/%s page %d ...", year, season, page)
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
        if page > 50:  # Safety guard against broken pagination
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
        has_prequel = bool(cached.get("has_prequel", False))
        return has_prequel or title_flag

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
    except JikanAPIError as exc:
        logger.warning("Relations fetch failed for mal_id=%s (%s); using title heuristic.", mal_id_str, exc)
        return title_flag


def build_snapshot_rows(
    client: JikanClient,
    season_entries: list[dict[str, Any]],
    timestamp_utc: str,
    now_utc: datetime,
    overrides: dict[str, Any],
    relations_cache: dict[str, Any],
    fetch_relations: bool = True,
) -> list[dict[str, Any]]:
    """Build CSV rows for all season entries, fetching /statistics for eligible & borderline shows."""
    rows: list[dict[str, Any]] = []

    # Sort by members descending so highest-priority shows are logged/fetched first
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
        fal_premiere_week = compute_fal_premiere_week(aired_from)
        fal_eligible, should_fetch_stats, eligibility_note = evaluate_fal_eligibility(
            anime, aired_from, overrides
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
                "[%d/%d] Fetching stats for mal_id=%d (%s) [%s]",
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
            except JikanAPIError as exc:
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

        rows.append(
            {
                "timestamp_utc": timestamp_utc,
                "mal_id": mal_id,
                "title": title,
                "title_english": title_english,
                "mal_url": mal_url,
                "type": anime_type,
                "source": source,
                "studios": studios,
                "duration": duration,
                "is_sequel": str(bool(is_sequel)),
                "episodes": episodes_val,
                "aired_from": aired_from,
                "fal_premiere_week": fal_premiere_week,
                "fal_eligible": str(bool(fal_eligible)),
                "eligibility_note": eligibility_note,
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
        "Built %d rows (stats fetched=%d/%d, stats failed=%d).",
        len(rows),
        stats_fetched,
        stats_targets,
        stats_failed,
    )
    return rows


def append_rows_to_csv(rows: list[dict[str, Any]], csv_path: Path = HISTORY_CSV_PATH) -> None:
    """Append rows to history CSV, creating header if the file is new or empty."""
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = csv_path.exists() and csv_path.stat().st_size > 0

    if file_exists:
        # Ensure schema compatibility if columns are ever inspected
        with csv_path.open("r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            existing_header = next(reader, None)
        if existing_header and existing_header != CSV_COLUMNS:
            raise RuntimeError(
                f"Existing CSV header mismatch in {csv_path}: expected {CSV_COLUMNS}, found {existing_header}"
            )

    with csv_path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        if not file_exists:
            writer.writeheader()
        writer.writerows(rows)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch Winter 2027 MAL stats via Jikan API v4.")
    parser.add_argument(
        "--output",
        type=Path,
        default=HISTORY_CSV_PATH,
        help="Path to history CSV file (default: data/winter_2027_history.csv)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.1,
        help="Minimum delay in seconds between Jikan API requests (default: 1.1)",
    )
    parser.add_argument(
        "--skip-relations",
        action="store_true",
        help="Skip /anime/{id}/relations lookups and use title-only sequel inference",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    now_utc = datetime.now(timezone.utc)
    timestamp_utc = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")

    overrides = load_overrides(OVERRIDES_PATH)
    relations_cache = load_relations_cache(RELATIONS_CACHE_PATH)
    client = JikanClient(min_delay=args.delay)

    try:
        season_entries = fetch_season_anime(client, year=SEASON_YEAR, season=SEASON_NAME)
    except JikanAPIError as exc:
        logger.error("Fatal error fetching Winter 2027 season list: %s", exc)
        return 1

    if not season_entries:
        logger.error("Jikan returned 0 entries for %d %s; aborting without writing CSV.", SEASON_YEAR, SEASON_NAME)
        return 1

    rows = build_snapshot_rows(
        client=client,
        season_entries=season_entries,
        timestamp_utc=timestamp_utc,
        now_utc=now_utc,
        overrides=overrides,
        relations_cache=relations_cache,
        fetch_relations=not args.skip_relations,
    )

    append_rows_to_csv(rows, csv_path=args.output)
    if not args.skip_relations:
        save_relations_cache(relations_cache, RELATIONS_CACHE_PATH)

    logger.info("Successfully appended %d rows at %s to %s", len(rows), timestamp_utc, args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())

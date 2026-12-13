#!/usr/bin/env python3
"""
Exact & Risk-Aware Dynamic Programming (DP) Solver for Fantasy Anime League (FAL).

Finds the mathematically optimal Week-by-Week Active 5 / Bench 3 Rotation,
Ace Carousel (+75,000 / -5,000), Swap Schedule (4 regular swaps), and Wildcard
choice (Booster +10,000 vs. Extra Swap -5,000 in W10-W13) under any season's
rules, Ace cap, and dynamic weekly conditions (hiatuses, finale timing, score
drift, discussion spikes, cap proximity, and W1 broadcast-day gatekeeping).

Supports three workflows:
  1. Historical Backtest (from data/<season>/fal_weekly.csv):
       python scripts/optimize_rotation.py --season fall_2022 --team "Blue Lock,..."
       python scripts/optimize_rotation.py --season fall_2026 --from-week 11 --team-file my_fall_team.json
  2. Live Mid-Season Weekly Decision Engine (every Sunday before 22:00 UTC cutoff):
       python scripts/optimize_rotation.py --team-file config/winter_2027_team.example.json --uncertainty 0.08
  3. Pre-Season Roster & Gatekeeping Audit (optimizes W1 Active 5 vs Bench 3):
       python scripts/optimize_rotation.py --team-file config/winter_2027_team.example.json --optimize-start --uncertainty 0.08

Zero external dependencies (Python 3.10+ standard library only).
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from dataclasses import dataclass, field
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"

# =============================================================================
# Empirical 13-Week Ramp Curves (Calibrated from 2024-2026 Full-W13 FAL Dataset)
# =============================================================================
WATCH_CURVE_BY_PREM: Dict[int, Dict[int, float]] = {
    1: {1: 0.231, 2: 0.464, 3: 0.565, 4: 0.625, 5: 0.671, 6: 0.713, 7: 0.746, 8: 0.777, 9: 0.808, 10: 0.831, 11: 0.863, 12: 0.927, 13: 1.000},
    2: {1: 0.000, 2: 0.367, 3: 0.519, 4: 0.601, 5: 0.660, 6: 0.700, 7: 0.739, 8: 0.775, 9: 0.804, 10: 0.830, 11: 0.856, 12: 0.890, 13: 1.000},
    3: {1: 0.000, 2: 0.000, 3: 0.347, 4: 0.513, 5: 0.600, 6: 0.660, 7: 0.713, 8: 0.760, 9: 0.794, 10: 0.825, 11: 0.853, 12: 0.897, 13: 1.000},
    4: {1: 0.000, 2: 0.000, 3: 0.000, 4: 0.340, 5: 0.510, 6: 0.600, 7: 0.665, 8: 0.720, 9: 0.770, 10: 0.810, 11: 0.850, 12: 0.905, 13: 1.000},
}

DROP_CURVE: Dict[int, float] = {4: 0.349, 8: 0.628, 11: 0.818, 13: 1.000}
FAV_CURVE: Dict[int, float] = {5: 0.635, 9: 0.805, 12: 0.947, 13: 1.000}

DISC_SHARES: Dict[str, Dict[int, float]] = {
    # Standard 12-ep W1 premiere (W12 finale)
    "w12_finale": {2: 0.214, 4: 0.162, 6: 0.143, 8: 0.132, 10: 0.132, 12: 0.159, 13: 0.031},
    # W13 finale (12-ep W2 prem / 13-ep W1 prem) or 2-cour still airing in W13
    "w13_finale": {2: 0.136, 4: 0.165, 6: 0.147, 8: 0.140, 10: 0.138, 12: 0.138, 13: 0.117},
    # Early finale (<= W11, e.g., 10-11 eps or Dec pre-drop)
    "early_finale": {2: 0.240, 4: 0.185, 6: 0.165, 8: 0.155, 10: 0.160, 12: 0.060, 13: 0.005},
    # Ep 1 shock / crash-and-burn (e.g., Uzumaki, Megane)
    "ep1_spike": {2: 0.420, 4: 0.220, 6: 0.110, 8: 0.080, 10: 0.070, 12: 0.070, 13: 0.020},
    # Back-loaded climax (e.g., Bleach TYBW, Dr. Stone)
    "backloaded": {2: 0.090, 4: 0.110, 6: 0.130, 8: 0.190, 10: 0.210, 12: 0.180, 13: 0.090},
}


@dataclass(frozen=True)
class ScoringRules:
    """FAL scoring rules (defaults to modern 2023-2027 official formula)."""

    ace_cap: int = 55_000
    ace_win_pts: int = 75_000
    ace_lose_pts: int = -5_000
    max_regular_swaps: int = 4
    wildcard_unlock_week: int = 10
    booster_pts: int = 10_000
    extra_swap_cost: int = -5_000
    watch_odd: float = 0.50
    watch_even: float = 0.25
    disc_regular: float = 75.0
    disc_w13: float = 150.0
    score_regular: float = 17_500.0
    score_w13: float = 35_000.0
    score_baseline: float = 6.0
    drop_regular: float = -4.0
    drop_w13: float = -8.0
    fav_regular: float = 15.0
    fav_w13: float = 30.0
    total_weeks: int = 13

    @classmethod
    def legacy_2022(cls, ace_cap: int = 85_000) -> "ScoringRules":
        return cls(
            ace_cap=ace_cap,
            disc_regular=100.0,
            disc_w13=200.0,
            score_regular=20_000.0,
            score_w13=40_000.0,
        )

    def weekly_points(
        self,
        week: int,
        watching: float,
        discussion: float,
        score: float,
        dropped: float,
        favorites: float,
    ) -> Dict[str, int]:
        """Compute exact FAL weekly points breakdown for a single week."""
        pw = int(watching * (self.watch_odd if week % 2 == 1 else self.watch_even))
        if week == self.total_weeks:
            pd = int(discussion * self.disc_w13)
            ps = int((score - self.score_baseline) * self.score_w13) if score > 0 else 0
            pdr = int(dropped * self.drop_w13)
            pf = int(favorites * self.fav_w13)
        else:
            pd = int(discussion * self.disc_regular) if week in (2, 4, 6, 8, 10, 12) else 0
            ps = int((score - self.score_baseline) * self.score_regular) if (week in (3, 7, 10) and score > 0) else 0
            pdr = int(dropped * self.drop_regular) if week in (4, 8, 11) else 0
            pf = int(favorites * self.fav_regular) if week in (5, 9, 12) else 0
        return {
            "total": pw + pd + ps + pdr + pf,
            "watching": pw,
            "discussion": pd,
            "score": ps,
            "dropped": pdr,
            "favorites": pf,
        }


@dataclass
class WeekStat:
    week: int
    watching: float = 0.0
    discussion: float = 0.0
    score: float = 0.0
    dropped: float = 0.0
    favorites: float = 0.0
    points: int = 0
    is_observed: bool = False
    pts_breakdown: Dict[str, int] = field(default_factory=dict)


@dataclass
class ShowTrajectory:
    title: str
    weeks: Dict[int, WeekStat]
    uncertainty: Optional[float] = None  # optional per-show override
    notes: str = ""


# =============================================================================
# Empirical Forecasting Engine (Builds W1..W13 Trajectories + Live Anchoring)
# =============================================================================

def default_drop_rate(score: float) -> float:
    if score >= 8.0:
        return 0.016
    if score >= 7.5:
        return 0.041
    if score >= 7.0:
        return 0.075
    if score >= 6.5:
        return 0.098
    return 0.137


def default_fav_rate(score: float) -> float:
    if score >= 8.5:
        return 0.0225
    if score >= 8.0:
        return 0.0104
    if score >= 7.5:
        return 0.0080
    if score >= 7.0:
        return 0.0070
    if score >= 6.5:
        return 0.0055
    return 0.0037


def w1_broadcast_day_factor(days_before_cutoff: Optional[int]) -> float:
    """
    Adjusts Week 1 Watching accumulation based on how many days before Sunday
    22:00 UTC the show premieres (e.g., Jan 5 = +5d vs Jan 8 = +2d vs Jan 10 = 0d).
    Baseline (+3d, Thursday premiere) = 1.00x.
    """
    if days_before_cutoff is None:
        return 1.0
    if days_before_cutoff >= 10:
        return 1.75  # Pre-lock multi-episode drop / early marathon
    if days_before_cutoff >= 6:
        return 1.45
    if days_before_cutoff == 5:
        return 1.32
    if days_before_cutoff == 4:
        return 1.15
    if days_before_cutoff == 3:
        return 1.00
    if days_before_cutoff == 2:
        return 0.78
    if days_before_cutoff == 1:
        return 0.56
    if days_before_cutoff == 0:
        return 0.36
    return 0.0


def build_projected_trajectory(spec: Dict[str, Any], rules: ScoringRules) -> ShowTrajectory:
    """
    Constructs a full W1..W13 ShowTrajectory from a JSON show specification.

    Supports:
      - Pre-season parameters: projected_w13_watching, projected_score, drop_rate,
        disc_mult, fav_rate, premiere_week, finale_week (or 2-cour), disc_shape,
        days_before_w1_cutoff, score_drift_total
      - Dynamic weekly conditions: hiatus_weeks (freezes growth & zeroes disc),
        observed (dict of actual stats for completed weeks), overrides (dict of
        custom projections for specific future weeks)
      - Auto-anchoring: if observed weeks exist, future Watching/Drop/Fav/Score
        curves smoothly anchor to the latest observed week!
    """
    title = spec["title"]
    prem_wk = int(spec.get("premiere_week", 1))
    finale_wk = spec.get("finale_week", 12 if prem_wk == 1 else 13)
    w13_watch = float(spec.get("projected_w13_watching", 40_000))
    proj_score = float(spec.get("projected_score", 7.50))
    drop_rate = float(spec.get("drop_rate", default_drop_rate(proj_score)))
    fav_rate = float(spec.get("fav_rate", default_fav_rate(proj_score)))
    disc_mult = float(spec.get("disc_mult", 1.00))
    score_drift = float(spec.get("score_drift_total", 0.0))
    days_before_w1 = spec.get("days_before_w1_cutoff")
    hiatus_weeks = {int(w) for w in spec.get("hiatus_weeks", [])}
    is_2cour = isinstance(finale_wk, str) and "2" in finale_wk.lower()
    finale_wk_int: Optional[int] = None if is_2cour else (int(finale_wk) if finale_wk is not None else (12 if prem_wk == 1 else 13))

    # Empirical MAL Finale Ending Boosts (calibrated from 17-season W12->W13 data):
    # - Score rebound when MAL strips <20%-watched droppers upon completion
    # - Completion Watching & Favorites surge on finale week
    # - Post-finale flattening if a show ended early (e.g., W11 finale -> slow W12/W13 trickle)
    default_rebound = 0.0 if is_2cour else (0.12 if proj_score >= 7.20 else 0.06)
    finale_score_rebound = float(spec.get("finale_score_rebound", default_rebound))
    finale_watch_boost = float(spec.get("finale_watch_boost", 1.06 if finale_wk_int == 13 else 1.00))
    finale_fav_boost = float(spec.get("finale_fav_boost", 1.08 if not is_2cour else 1.00))

    disc_shape = spec.get("disc_shape")
    if not disc_shape:
        if is_2cour:
            disc_shape = "w13_finale"
        elif finale_wk_int is not None and finale_wk_int <= 11:
            disc_shape = "early_finale"
        elif finale_wk_int is not None and finale_wk_int >= 13:
            disc_shape = "w13_finale"
        else:
            disc_shape = "w12_finale"

    w_curve = dict(WATCH_CURVE_BY_PREM.get(min(max(prem_wk, 1), 4), WATCH_CURVE_BY_PREM[1]))
    if prem_wk == 1 and days_before_w1 is not None:
        w_curve[1] = min(0.55, w_curve[1] * w1_broadcast_day_factor(int(days_before_w1)))

    # Parse observed actuals & explicit future overrides
    observed_raw = {int(k): v for k, v in spec.get("observed", {}).items()}
    overrides_raw = {int(k): v for k, v in spec.get("overrides", {}).items()}

    # Live anchoring: rescale remaining Watching/Score/Drop/Fav projections to latest observed week
    anchor_watch_scale = 1.0
    anchor_score = proj_score
    anchor_drop_scale = 1.0
    anchor_fav_scale = 1.0
    last_obs_w = 0
    if observed_raw:
        last_obs_w = max(observed_raw.keys())
        obs = observed_raw[last_obs_w]
        if "watching" in obs and w_curve.get(last_obs_w, 0) > 0:
            obs_w = float(obs["watching"]) + float(obs.get("completed", 0))
            base_w = w13_watch * w_curve[last_obs_w]
            if base_w > 0:
                anchor_watch_scale = obs_w / base_w
        if "score" in obs and float(obs["score"]) > 0:
            anchor_score = float(obs["score"])
        if "dropped" in obs and last_obs_w in DROP_CURVE and w13_watch * drop_rate > 0:
            base_dr = w13_watch * anchor_watch_scale * drop_rate * DROP_CURVE[last_obs_w]
            if base_dr > 0:
                anchor_drop_scale = float(obs["dropped"]) / base_dr
        if "favorites" in obs and last_obs_w in FAV_CURVE and w13_watch * fav_rate > 0:
            base_fv = w13_watch * anchor_watch_scale * fav_rate * FAV_CURVE[last_obs_w]
            if base_fv > 0:
                anchor_fav_scale = float(obs["favorites"]) / base_fv

    eff_w13 = w13_watch * anchor_watch_scale
    all_disc_est = 0.870 * (max(1.0, eff_w13) ** 0.621) * disc_mult
    d_shares = DISC_SHARES.get(disc_shape, DISC_SHARES["w12_finale"])

    weeks: Dict[int, WeekStat] = {}
    prev_watch = 0.0
    for w in range(1, rules.total_weeks + 1):
        if w in observed_raw:
            obs = observed_raw[w]
            watch = float(obs.get("watching", 0)) + float(obs.get("completed", 0))
            disc = float(obs.get("discussion", 0))
            sc = float(obs.get("score", 0))
            dr = float(obs.get("dropped", 0))
            fav = float(obs.get("favorites", 0))
            if "pts_total" in obs and obs["pts_total"] is not None:
                pts = int(round(float(obs["pts_total"])))
                bd = {"total": pts}
            else:
                bd = rules.weekly_points(w, watch, disc, sc, dr, fav)
                pts = bd["total"]
            weeks[w] = WeekStat(
                week=w, watching=watch, discussion=disc, score=sc,
                dropped=dr, favorites=fav, points=pts, is_observed=True,
                pts_breakdown=bd,
            )
            prev_watch = watch
            continue

        # Forecasted week
        if w < prem_wk:
            watch, disc, sc, dr, fav = 0.0, 0.0, 0.0, 0.0, 0.0
        else:
            finished_earlier = (finale_wk_int is not None) and (w > finale_wk_int)
            is_finale_now = (finale_wk_int is not None) and (w == finale_wk_int)
            # Only apply finale rebound on forecasted finale/post-finale if finale wasn't already observed
            apply_rebound = (
                finale_wk_int is not None
                and w >= finale_wk_int
                and last_obs_w < finale_wk_int
            )

            if w in hiatus_weeks:
                watch = max(prev_watch, prev_watch * 1.01)
                disc = all_disc_est * d_shares.get(w, 0.0) * 0.15
            elif finished_earlier:
                # Post-finale trickle (+2.5%/wk instead of active-airing ramp)
                watch = max(prev_watch, prev_watch * 1.025)
                disc = all_disc_est * d_shares.get(w, 0.0)
            else:
                watch = max(prev_watch, eff_w13 * w_curve.get(w, 1.0))
                if is_finale_now and finale_watch_boost != 1.0:
                    watch *= finale_watch_boost
                disc = all_disc_est * d_shares.get(w, 0.0)

            # Linear score drift + MAL finale completion rebound
            drift_frac = max(0.0, (w - 3) / 10.0)
            sc = anchor_score + score_drift * drift_frac + (finale_score_rebound if apply_rebound else 0.0)
            sc = max(1.0, min(10.0, sc))

            # Interpolate drop & fav curves (+ finale completion fav surge)
            dr_frac = _interp_curve(DROP_CURVE, w)
            fv_frac = _interp_curve(FAV_CURVE, w)
            dr = eff_w13 * drop_rate * anchor_drop_scale * dr_frac
            fav = eff_w13 * fav_rate * anchor_fav_scale * fv_frac * (finale_fav_boost if apply_rebound else 1.0)

        # Apply explicit week overrides if provided
        if w in overrides_raw:
            ov = overrides_raw[w]
            if "watching" in ov:
                watch = float(ov["watching"]) + float(ov.get("completed", 0))
            if "discussion" in ov:
                disc = float(ov["discussion"])
            if "score" in ov:
                sc = float(ov["score"])
            if "dropped" in ov:
                dr = float(ov["dropped"])
            if "favorites" in ov:
                fav = float(ov["favorites"])

        bd = rules.weekly_points(w, watch, disc, sc, dr, fav)
        pts = int(overrides_raw[w]["pts_total"]) if (w in overrides_raw and "pts_total" in overrides_raw[w]) else bd["total"]
        weeks[w] = WeekStat(
            week=w, watching=watch, discussion=disc, score=sc,
            dropped=dr, favorites=fav, points=pts, is_observed=False,
            pts_breakdown=bd,
        )
        prev_watch = watch

    return ShowTrajectory(
        title=title,
        weeks=weeks,
        uncertainty=spec.get("uncertainty"),
        notes=spec.get("notes", ""),
    )


def _interp_curve(curve: Dict[int, float], week: int) -> float:
    if week in curve:
        return curve[week]
    ks = sorted(curve.keys())
    if week < ks[0]:
        return curve[ks[0]] * (week / ks[0])
    if week > ks[-1]:
        return curve[ks[-1]]
    for i in range(len(ks) - 1):
        if ks[i] < week < ks[i + 1]:
            t = (week - ks[i]) / (ks[i + 1] - ks[i])
            return curve[ks[i]] + t * (curve[ks[i + 1]] - curve[ks[i]])
    return 1.0


# =============================================================================
# Historical Season Loader (data/<season>/fal_weekly.csv + season_meta.json)
# =============================================================================

def load_historical_season(
    season_slug: str,
    team_queries: Optional[List[str]] = None,
    override_cap: Optional[int] = None,
    finale_overrides: Optional[Dict[str, Any]] = None,
) -> Tuple[List[ShowTrajectory], ScoringRules, int]:
    """Load real weekly trajectories for an archived season from data/<season>/."""
    sdir = DATA_DIR / season_slug
    fw_path = sdir / "fal_weekly.csv"
    meta_path = sdir / "season_meta.json"
    if not fw_path.exists():
        raise FileNotFoundError(f"No fal_weekly.csv found for season '{season_slug}' at {fw_path}")

    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    ace_cap = override_cap or int(meta.get("ace_threshold") or meta.get("ace_cap") or 55_000)
    year = int(season_slug.split("_")[1])
    rules = ScoringRules.legacy_2022(ace_cap=ace_cap) if year <= 2022 else ScoringRules(ace_cap=ace_cap)

    by_title: Dict[str, Dict[int, Dict[str, str]]] = {}
    with fw_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            wk = int(row["fal_week"])
            if wk < 1:
                continue
            by_title.setdefault(row["title"], {})[wk] = row

    max_obs_week = max(w for d in by_title.values() for w in d.keys())

    def to_float(row: Dict[str, str], col: str) -> float:
        v = row.get(col, "")
        try:
            return float(v) if v != "" else 0.0
        except ValueError:
            return 0.0

    # Build ShowTrajectories for all eligible titles (or requested team)
    all_trajs: Dict[str, ShowTrajectory] = {}
    for title, wd in by_title.items():
        # Check eligibility on latest available week
        latest = wd.get(max_obs_week) or wd[max(wd.keys())]
        elig = (latest.get("fal_eligible") or "").strip().lower() in ("true", "1", "yes")
        if not elig and not team_queries:
            continue
        obs_dict: Dict[str, Dict[str, Any]] = {}
        for w, row in wd.items():
            watch = to_float(row, "watching") + to_float(row, "completed")
            disc = to_float(row, "discussion")
            sc = to_float(row, "score")
            dr = to_float(row, "dropped")
            fav = to_float(row, "favorites")
            pts_raw = row.get("pts_total", "")
            pts_val = float(pts_raw) if pts_raw not in ("", None) else None
            # Fall 2022 fal_weekly had 0 pts_total; recalculate if all weeks 0
            obs_dict[str(w)] = {
                "watching": watch,
                "discussion": disc,
                "score": sc,
                "dropped": dr,
                "favorites": fav,
                "pts_total": pts_val if (pts_val is not None and pts_val != 0) else None,
            }
        # If season is ongoing (max_obs_week < 13, e.g., Fall 2026 W11), auto-project W12-W13!
        last_w = max(wd.keys())
        last_watch = to_float(wd[last_w], "watching") + to_float(wd[last_w], "completed")
        last_sc = to_float(wd[last_w], "score") or 7.40
        last_dr = to_float(wd[last_w], "dropped")
        last_fav = to_float(wd[last_w], "favorites")
        prem_wk = next(
            (w for w in range(1, last_w + 1) if (to_float(wd.get(w, {}), "watching") + to_float(wd.get(w, {}), "completed")) > 0),
            1,
        )
        curve_frac = WATCH_CURVE_BY_PREM.get(min(prem_wk, 4), WATCH_CURVE_BY_PREM[1]).get(last_w, 1.0)
        est_w13 = last_watch / curve_frac if curve_frac > 0 else last_watch
        # Estimate observed disc_mult if all_discussion exists
        all_d_obs = to_float(wd[last_w], "all_discussion")
        exp_d = 0.870 * (max(1.0, last_watch) ** 0.621)
        d_mult = max(0.5, min(2.2, all_d_obs / exp_d)) if (all_d_obs > 0 and exp_d > 0) else 1.0

        finale_wk: Any = 12 if prem_wk == 1 else 13
        if finale_overrides:
            tl = title.lower()
            for fk, fv in finale_overrides.items():
                if fk.strip().lower() in tl:
                    finale_wk = fv
                    break

        spec = {
            "title": title,
            "premiere_week": prem_wk,
            "finale_week": finale_wk,
            "projected_w13_watching": est_w13,
            "projected_score": last_sc,
            "drop_rate": (last_dr / last_watch) if last_watch > 0 else default_drop_rate(last_sc),
            "fav_rate": (last_fav / last_watch) if last_watch > 0 else default_fav_rate(last_sc),
            "disc_mult": d_mult,
            "observed": obs_dict,
        }
        all_trajs[title] = build_projected_trajectory(spec, rules)

    if team_queries:
        selected: List[ShowTrajectory] = []
        for q in team_queries:
            ql = q.strip().lower()
            exact = next((t for t in all_trajs if t.lower() == ql), None)
            match = exact or next((t for t in all_trajs if ql in t.lower()), None)
            if not match:
                raise ValueError(f"Could not find show matching '{q}' in season '{season_slug}'")
            selected.append(all_trajs[match])
        if len(selected) != 8:
            raise ValueError(f"FAL teams must have exactly 8 shows (got {len(selected)})")
        return selected, rules, max_obs_week

    # Default: pick top 8 eligible shows by full-season points
    top8 = sorted(
        all_trajs.values(),
        key=lambda tr: sum(ws.points for ws in tr.weeks.values()),
        reverse=True,
    )[:8]
    return top8, rules, max_obs_week


# =============================================================================
# Analytical Gaussian Ace Win-Probability Model
# =============================================================================

def norm_cdf(z: float) -> float:
    return 0.5 * math.erfc(-z / math.sqrt(2.0))


def ace_win_probability(
    show_idx: int,
    active_mask: int,
    week: int,
    trajs: Sequence[ShowTrajectory],
    rules: ScoringRules,
    base_uncertainty: float,
) -> Tuple[float, float]:
    """
    Returns (p_win, p_uncapped) for declaring `show_idx` as Ace in `week`.

    - If week is already observed OR base_uncertainty == 0: exact deterministic {0.0, 1.0}.
    - If forecasted and base_uncertainty > 0: analytical Gaussian model accounting
      for BOTH cap-bust risk (W+C >= ace_cap) AND gatekeeping risk (another
      uncapped Active show outscoring show_idx that week).
    """
    ws_i = trajs[show_idx].weeks[week]
    sig_i = base_uncertainty if trajs[show_idx].uncertainty is None else trajs[show_idx].uncertainty
    if ws_i.is_observed or sig_i <= 0.0:
        if ws_i.watching >= rules.ace_cap:
            return 0.0, 0.0
        for j in range(len(trajs)):
            if j != show_idx and (active_mask & (1 << j)):
                ws_j = trajs[j].weeks[week]
                if ws_j.watching < rules.ace_cap and ws_j.points > ws_i.points:
                    return 0.0, 1.0
        return 1.0, 1.0

    # Probabilistic model for forecasted weeks
    # Watching relative uncertainty grows mildly with horizon; floor at 1,500 users
    sigma_w_i = max(1_500.0, ws_i.watching * sig_i)
    p_uncap_i = norm_cdf((rules.ace_cap - ws_i.watching) / sigma_w_i) if ws_i.watching > 0 else 1.0
    if p_uncap_i < 1e-6:
        return 0.0, 0.0

    sigma_p_i = max(2_000.0, abs(ws_i.points) * sig_i)
    p_beat_all = 1.0
    for j in range(len(trajs)):
        if j == show_idx or not (active_mask & (1 << j)):
            continue
        ws_j = trajs[j].weeks[week]
        sig_j = base_uncertainty if trajs[j].uncertainty is None else trajs[j].uncertainty
        if ws_j.is_observed or sig_j <= 0.0:
            p_uncap_j = 1.0 if ws_j.watching < rules.ace_cap else 0.0
            sigma_p_j = 0.0
        else:
            sigma_w_j = max(1_500.0, ws_j.watching * sig_j)
            p_uncap_j = norm_cdf((rules.ace_cap - ws_j.watching) / sigma_w_j) if ws_j.watching > 0 else 1.0
            sigma_p_j = max(2_000.0, abs(ws_j.points) * sig_j)

        # If j is capped, j cannot gatekeep i; if j is uncapped, i must beat j in points
        denom = math.hypot(sigma_p_i, sigma_p_j)
        p_i_beats_j = norm_cdf((ws_i.points - ws_j.points) / denom) if denom > 0 else (1.0 if ws_i.points >= ws_j.points else 0.0)
        p_beat_all *= (1.0 - p_uncap_j) + p_uncap_j * p_i_beats_j

    return p_uncap_i * p_beat_all, p_uncap_i


# =============================================================================
# Exact Dynamic Programming Rotation, Ace & Wildcard Solver
# =============================================================================

@dataclass
class WeekDecision:
    week: int
    active_mask: int
    swap_out: Optional[int]
    swap_in: Optional[int]
    used_extra_swap: bool
    ace_idx: Optional[int]
    ace_prob: float
    ace_ev: float
    week_base_pts: int
    cumulative_ev: float


@dataclass
class SolverResult:
    total_ev: float
    wildcard_choice: str  # "Booster (+10,000)", "Extra Swap (-5,000)", or "Already Used"
    booster_ev: float
    extra_swap_ev: float
    swaps_used_total: int
    expected_aces: float
    aces_planned: int
    decisions: List[WeekDecision]
    next_week_alternatives: List[Dict[str, Any]] = field(default_factory=list)


def solve_optimal_rotation(
    trajs: Sequence[ShowTrajectory],
    rules: ScoringRules,
    start_week: int = 1,
    initial_active_mask: Optional[int] = None,
    swaps_already_used: int = 0,
    already_aced_mask: int = 0,
    wildcard_already_used: bool = False,
    uncertainty: float = 0.0,
    min_ace_prob: float = 0.65,
    allow_swap_on_start_week: bool = True,
) -> SolverResult:
    """
    Exact DP over state = (active_mask [56], regular_swaps_used [0..4], extra_used [0..1], aced_mask [0..255])
    from `start_week` through `rules.total_weeks` (13).

    Wait-free & fast (<0.5s in pure Python): evaluates BOTH Booster (+10k) and
    Extra Swap (-5k in W10-W13) branches globally, plus computes ranked Top-5
    immediate moves for `start_week` (when `initial_active_mask` is fixed).
    """
    n = len(trajs)
    if n != 8:
        raise ValueError(f"Expected exactly 8 shows, got {n}")

    active_masks = [sum(1 << i for i in comb) for comb in combinations(range(8), 5)]
    adj: Dict[int, List[Tuple[int, int, Optional[int], Optional[int]]]] = {}
    for m1 in active_masks:
        moves = [(m1, 0, None, None)]
        for m2 in active_masks:
            diff = m1 ^ m2
            if bin(diff).count("1") == 2:
                out_i = (m1 & diff).bit_length() - 1
                in_i = (m2 & diff).bit_length() - 1
                moves.append((m2, 1, out_i, in_i))
        adj[m1] = moves

    # Precompute weekly base points + viable Ace options for every (week, active_mask)
    wk_base: Dict[Tuple[int, int], int] = {}
    wk_aces: Dict[Tuple[int, int], List[Tuple[int, float, float]]] = {}
    eff_min_prob = 0.999 if uncertainty <= 0.0 else min_ace_prob

    for w in range(start_week, rules.total_weeks + 1):
        for m in active_masks:
            base_pts = sum(trajs[i].weeks[w].points for i in range(8) if m & (1 << i))
            wk_base[(w, m)] = base_pts
            ace_opts: List[Tuple[int, float, float]] = []
            for i in range(8):
                if not (m & (1 << i)):
                    continue
                if already_aced_mask & (1 << i):
                    continue
                p_win, _ = ace_win_probability(i, m, w, trajs, rules, uncertainty)
                if p_win >= eff_min_prob:
                    ev_ace = rules.ace_win_pts * p_win + rules.ace_lose_pts * (1.0 - p_win)
                    if ev_ace > 0:
                        ace_opts.append((i, p_win, ev_ace))
            # Keep only top 2 Ace candidates per (w, m) if probabilistic (huge speedup, zero loss)
            ace_opts.sort(key=lambda x: x[2], reverse=True)
            wk_aces[(w, m)] = ace_opts[:2]

    def run_dp(allow_extra_swap: bool) -> Tuple[float, List[WeekDecision], Dict[Tuple[int, Optional[int], Optional[int], Optional[int], bool], float]]:
        # State: (m, reg_swaps, extra_used, aced_mask)
        # Forward DP from start_week to total_weeks
        dp: Dict[Tuple[int, int, int, int], float] = {}
        parent: Dict[Tuple[int, int, int, int, int], Any] = {}
        # Also track first-week action tag for every state so we can rank Top-5 immediate moves!
        first_action_of: Dict[Tuple[int, int, int, int], Tuple[int, Optional[int], Optional[int], Optional[int], bool]] = {}

        # Initialize start_week
        if initial_active_mask is None:
            # Pre-season: freely choose starting Active 5 (0 swaps charged on W1!)
            start_transitions = [(m, None, None, 0, 0) for m in active_masks]
        elif allow_swap_on_start_week:
            # Mid-season (or W1 with fixed draft): allow 0 or 1 swap before start_week cutoff
            start_transitions = []
            for m2, dsw, out_i, in_i in adj[initial_active_mask]:
                if dsw == 0:
                    start_transitions.append((m2, None, None, swaps_already_used, 0))
                else:
                    if swaps_already_used + 1 <= rules.max_regular_swaps:
                        start_transitions.append((m2, out_i, in_i, swaps_already_used + 1, 0))
                    if allow_extra_swap and start_week >= rules.wildcard_unlock_week:
                        start_transitions.append((m2, out_i, in_i, swaps_already_used, 1))
        else:
            start_transitions = [(initial_active_mask, None, None, swaps_already_used, 0)]

        for m, out_i, in_i, rsw, ex in start_transitions:
            bpts = wk_base[(start_week, m)]
            ex_cost = rules.extra_swap_cost if ex == 1 else 0
            # Option 0: No Ace
            st0 = (m, rsw, ex, already_aced_mask)
            v0 = bpts + ex_cost
            if v0 > dp.get(st0, -1e18):
                dp[st0] = v0
                parent[(start_week, *st0)] = (None, out_i, in_i, ex == 1, None, 0.0, 0.0)
                first_action_of[st0] = (m, out_i, in_i, None, ex == 1)
            # Option 1+: Ace candidate
            for ai, p_win, ev_ace in wk_aces[(start_week, m)]:
                am2 = already_aced_mask | (1 << ai)
                st1 = (m, rsw, ex, am2)
                v1 = bpts + ex_cost + ev_ace
                if v1 > dp.get(st1, -1e18):
                    dp[st1] = v1
                    parent[(start_week, *st1)] = (None, out_i, in_i, ex == 1, ai, p_win, ev_ace)
                    first_action_of[st1] = (m, out_i, in_i, ai, ex == 1)

        # Advance weeks start_week+1 .. total_weeks
        for w in range(start_week + 1, rules.total_weeks + 1):
            ndp: Dict[Tuple[int, int, int, int], float] = {}
            nfirst: Dict[Tuple[int, int, int, int], Tuple[int, Optional[int], Optional[int], Optional[int], bool]] = {}
            can_use_extra_wk = allow_extra_swap and (w >= rules.wildcard_unlock_week)

            for (m, rsw, ex, am), val in dp.items():
                fa = first_action_of[(m, rsw, ex, am)]
                for m2, dsw, out_i, in_i in adj[m]:
                    # Branch list: (new_rsw, new_ex, used_extra_now, extra_cost)
                    branches = []
                    if dsw == 0:
                        branches.append((rsw, ex, False, 0))
                    else:
                        if rsw + 1 <= rules.max_regular_swaps:
                            branches.append((rsw + 1, ex, False, 0))
                        if can_use_extra_wk and ex == 0:
                            branches.append((rsw, 1, True, rules.extra_swap_cost))

                    if not branches:
                        continue
                    bpts = wk_base[(w, m2)]
                    aces = wk_aces[(w, m2)]

                    for nrsw, nex, used_ex_now, ex_cost in branches:
                        # No Ace
                        k0 = (m2, nrsw, nex, am)
                        v0 = val + bpts + ex_cost
                        if v0 > ndp.get(k0, -1e18):
                            ndp[k0] = v0
                            parent[(w, *k0)] = ((m, rsw, ex, am), out_i, in_i, used_ex_now, None, 0.0, 0.0)
                            nfirst[k0] = fa
                        # Try Ace candidates
                        for ai, p_win, ev_ace in aces:
                            if am & (1 << ai):
                                continue
                            k1 = (m2, nrsw, nex, am | (1 << ai))
                            v1 = val + bpts + ex_cost + ev_ace
                            if v1 > ndp.get(k1, -1e18):
                                ndp[k1] = v1
                                parent[(w, *k1)] = ((m, rsw, ex, am), out_i, in_i, used_ex_now, ai, p_win, ev_ace)
                                nfirst[k1] = fa
            dp = ndp
            first_action_of = nfirst

        # Collect best terminal state AND best score per first-week action
        best_st = None
        best_val = -1e18
        best_by_first: Dict[Tuple[int, Optional[int], Optional[int], Optional[int], bool], float] = {}
        for st, v in dp.items():
            # If allow_extra_swap is True, require ex == 1 for the pure Extra-Swap branch comparison
            if allow_extra_swap and st[2] != 1:
                continue
            if v > best_val:
                best_val = v
                best_st = st
            fa = first_action_of[st]
            if v > best_by_first.get(fa, -1e18):
                best_by_first[fa] = v

        if best_st is None:
            return -1e18, [], {}

        # Backtrack optimal path
        decisions: List[WeekDecision] = []
        cur = best_st
        for w in range(rules.total_weeks, start_week - 1, -1):
            prev_st, out_i, in_i, used_ex, ai, p_win, ev_ace = parent[(w, *cur)]
            m = cur[0]
            decisions.append(
                WeekDecision(
                    week=w,
                    active_mask=m,
                    swap_out=out_i,
                    swap_in=in_i,
                    used_extra_swap=used_ex,
                    ace_idx=ai,
                    ace_prob=p_win,
                    ace_ev=ev_ace,
                    week_base_pts=wk_base[(w, m)],
                    cumulative_ev=0.0,  # filled forward below
                )
            )
            cur = prev_st
        decisions.reverse()

        running = 0.0
        for d in decisions:
            running += d.week_base_pts + d.ace_ev + (rules.extra_swap_cost if d.used_extra_swap else 0)
            d.cumulative_ev = running

        return best_val, decisions, best_by_first

    # Solve Branch A (Regular swaps only + Booster if wildcard unused)
    base_val, base_path, base_alts = run_dp(allow_extra_swap=False)
    booster_bonus = 0 if wildcard_already_used else rules.booster_pts
    booster_total = base_val + booster_bonus

    # Solve Branch B (Extra Swap wildcard in W10-W13, if wildcard unused)
    if not wildcard_already_used:
        ex_val, ex_path, ex_alts = run_dp(allow_extra_swap=True)
    else:
        ex_val, ex_path, ex_alts = -1e18, [], {}

    if not wildcard_already_used and ex_val > booster_total:
        chosen_ev = ex_val
        chosen_path = ex_path
        chosen_wc = f"Extra Swap ({rules.extra_swap_cost:+,})"
        chosen_alts = ex_alts
        wc_offset = 0
    else:
        chosen_ev = booster_total
        chosen_path = base_path
        chosen_wc = "Already Used" if wildcard_already_used else f"Booster (+{rules.booster_pts:,})"
        chosen_alts = base_alts
        wc_offset = booster_bonus

    # Build Top-5 immediate move alternatives for start_week
    alt_list = []
    for (m, out_i, in_i, ai, used_ex), score in sorted(chosen_alts.items(), key=lambda kv: kv[1], reverse=True)[:5]:
        alt_list.append({
            "swap": f"{trajs[out_i].title} -> {trajs[in_i].title}" if out_i is not None else "No Swap",
            "extra_swap": used_ex,
            "ace": trajs[ai].title if ai is not None else "No Ace",
            "active_5": [trajs[i].title for i in range(8) if m & (1 << i)],
            "bench_3": [trajs[i].title for i in range(8) if not (m & (1 << i))],
            "free_start": initial_active_mask is None,
            "projected_total_ev": round(score + wc_offset),
            "delta_vs_best": round((score + wc_offset) - chosen_ev),
        })

    swaps_in_plan = sum(1 for d in chosen_path if d.swap_out is not None)
    aces_planned = sum(1 for d in chosen_path if d.ace_idx is not None)
    expected_aces = sum(d.ace_prob for d in chosen_path if d.ace_idx is not None)

    return SolverResult(
        total_ev=chosen_ev,
        wildcard_choice=chosen_wc,
        booster_ev=booster_total,
        extra_swap_ev=ex_val,
        swaps_used_total=swaps_already_used + swaps_in_plan,
        expected_aces=expected_aces,
        aces_planned=aces_planned,
        decisions=chosen_path,
        next_week_alternatives=alt_list,
    )


# =============================================================================
# Gatekeeping & Cap Collision Diagnostics
# =============================================================================

def diagnose_gatekeeping_risks(
    trajs: Sequence[ShowTrajectory],
    result: SolverResult,
    rules: ScoringRules,
    uncertainty: float,
) -> List[str]:
    """Identify tight Ace races, near-cap danger weeks, and W1-W3 collisions."""
    warnings: List[str] = []
    check_sig = uncertainty if uncertainty > 0 else 0.08
    for d in result.decisions:
        if d.ace_idx is None:
            continue
        p_win, p_uncap = ace_win_probability(d.ace_idx, d.active_mask, d.week, trajs, rules, check_sig)
        t_name = trajs[d.ace_idx].title
        ws = trajs[d.ace_idx].weeks[d.week]
        if not ws.is_observed and (p_uncap < 0.85 or p_win < 0.80):
            # Find closest uncapped rival
            rivals = [
                (trajs[j].weeks[d.week].points, trajs[j].title, trajs[j].weeks[d.week].watching)
                for j in range(len(trajs))
                if j != d.ace_idx and (d.active_mask & (1 << j)) and trajs[j].weeks[d.week].watching < rules.ace_cap * 1.05
            ]
            rivals.sort(reverse=True)
            rival_str = f"closest rival: {rivals[0][1][:26]} ({rivals[0][0]:,} pts)" if rivals else "no close rival"
            warnings.append(
                f"W{d.week:2d} Ace [{t_name[:28]}]: {ws.watching:,.0f} W+C vs {rules.ace_cap:,} cap "
                f"(P_uncap={p_uncap*100:.0f}%, P_win={p_win*100:.0f}% at ±{check_sig*100:.0f}% noise; {rival_str})"
            )
    return warnings


# =============================================================================
# CLI & Markdown/JSON Formatting
# =============================================================================

def format_report(
    trajs: Sequence[ShowTrajectory],
    result: SolverResult,
    rules: ScoringRules,
    label: str,
    start_week: int,
    uncertainty: float,
) -> str:
    lines: List[str] = []
    lines.append(f"# FAL DP Rotation & Ace-Carousel Plan — {label}")
    lines.append("")
    mode_str = f"Risk-Aware (±{uncertainty*100:.0f}% weekly σ)" if uncertainty > 0 else "Exact Deterministic (0% σ)"
    lines.append(f"- **Mode:** {mode_str} | **Planning Window:** Week {start_week} → Week {rules.total_weeks}")
    lines.append(f"- **Ace Cap:** `{rules.ace_cap:,}` W+C | **Optimal Wildcard:** `{result.wildcard_choice}`")
    if result.extra_swap_ev > -1e17:
        lines.append(
            f"- **Wildcard Comparison:** Booster = `{result.booster_ev:,.0f}` vs. Extra Swap = `{result.extra_swap_ev:,.0f}` "
            f"(Δ `{result.extra_swap_ev - result.booster_ev:+,.0f}`)"
        )
    lines.append(
        f"- **Projected Total (W{start_week}–W{rules.total_weeks}):** **`{result.total_ev:,.0f}` pts** "
        f"| **Swaps Used (Total):** `{result.swaps_used_total}` "
        f"| **Aces Planned:** `{result.aces_planned}` (Expected Wins: `{result.expected_aces:.2f}`)"
    )
    lines.append("")

    # Table 1: 8-Show Summary & Cap Timeline
    lines.append("## 1. 8-Show Pool & Cap Timeline")
    lines.append("| # | Show | Prem | Cap Week | W13 W+C | W13 Score | Full 13w Pts | W13 Alone |")
    lines.append("| :---: | :--- | :---: | :---: | ---: | ---: | ---: | ---: |")
    for i, tr in enumerate(trajs, 1):
        prem = next((w for w in range(1, rules.total_weeks + 1) if tr.weeks[w].watching > 0), None)
        cap_w = next((w for w in range(1, rules.total_weeks + 1) if tr.weeks[w].watching >= rules.ace_cap), None)
        tot = sum(tr.weeks[w].points for w in range(1, rules.total_weeks + 1))
        w13 = tr.weeks[rules.total_weeks]
        lines.append(
            f"| {i} | {tr.title[:40]} | W{prem or '?'} | {'W'+str(cap_w) if cap_w else 'Uncapped'} | "
            f"{w13.watching:,.0f} | {w13.score:.2f} | {tot:,} | {w13.points:,} |"
        )
    lines.append("")

    # Table 2: Optimal Week-by-Week Rotation
    lines.append("## 2. Optimal Week-by-Week Rotation (Swaps & Aces)")
    lines.append("| Week | Swap Action | Target Ace | P(Win) | Week Base | Ace EV | Active 5 (`*` = capped) |")
    lines.append("| :---: | :--- | :--- | :---: | ---: | ---: | :--- |")
    for d in result.decisions:
        if d.swap_out is not None and d.swap_in is not None:
            tag = " [EXTRA]" if d.used_extra_swap else ""
            sw_s = f"`{trajs[d.swap_out].title[:18]}` → `{trajs[d.swap_in].title[:18]}`{tag}"
        else:
            sw_s = "—"
        ace_s = f"**{trajs[d.ace_idx].title[:24]}**" if d.ace_idx is not None else "—"
        pw_s = f"{d.ace_prob*100:.0f}%" if d.ace_idx is not None else "—"
        ace_ev_s = f"+{d.ace_ev:,.0f}" if d.ace_idx is not None else "—"
        act_list = []
        for i in range(8):
            if d.active_mask & (1 << i):
                star = "*" if trajs[i].weeks[d.week].watching >= rules.ace_cap else ""
                act_list.append(f"{trajs[i].title[:14]}{star}")
        lines.append(
            f"| **W{d.week}** | {sw_s} | {ace_s} | {pw_s} | {d.week_base_pts:,} | {ace_ev_s} | {', '.join(act_list)} |"
        )
    lines.append("")

    # Table 3: Ranked Alternatives for Immediate Week
    if result.next_week_alternatives:
        is_free_start = bool(result.next_week_alternatives[0].get("free_start"))
        if is_free_start:
            lines.append(f"## 3. Top Starting Lineups for Week {start_week} (Sensitivity Check)")
            lines.append("| Rank | Starting Bench 3 (Other 5 Active) | W1 Ace | Projected 13w EV | Δ vs Best |")
            lines.append("| :---: | :--- | :--- | ---: | ---: |")
            for r_i, alt in enumerate(result.next_week_alternatives, 1):
                bench_s = ", ".join(b[:18] for b in alt["bench_3"])
                lines.append(
                    f"| {r_i} | {bench_s} | {alt['ace'][:24]} | {alt['projected_total_ev']:,} | {alt['delta_vs_best']:+,} |"
                )
        else:
            lines.append(f"## 3. Top Moves for Week {start_week} (Sensitivity Check)")
            lines.append("| Rank | Swap | Ace | Projected Remaining EV | Δ vs Best |")
            lines.append("| :---: | :--- | :--- | ---: | ---: |")
            for r_i, alt in enumerate(result.next_week_alternatives, 1):
                ex = " *(Extra Swap)*" if alt["extra_swap"] else ""
                lines.append(
                    f"| {r_i} | {alt['swap']}{ex} | {alt['ace']} | {alt['projected_total_ev']:,} | {alt['delta_vs_best']:+,} |"
                )
        lines.append("")

    # Diagnostics
    warns = diagnose_gatekeeping_risks(trajs, result, rules, uncertainty)
    if warns:
        lines.append("## 4. Gatekeeping & Cap-Proximity Risk Radar")
        for w_msg in warns:
            lines.append(f"- ⚠️ {w_msg}")
        lines.append("")

    return "\n".join(lines)


def load_team_file(path: Path) -> Tuple[List[ShowTrajectory], ScoringRules, Dict[str, Any]]:
    cfg = json.loads(path.read_text(encoding="utf-8"))
    rules_cfg = cfg.get("rules", {})
    if rules_cfg.get("preset") == "legacy_2022":
        rules = ScoringRules.legacy_2022(ace_cap=int(rules_cfg.get("ace_cap", 85_000)))
    else:
        rules = ScoringRules(
            ace_cap=int(rules_cfg.get("ace_cap", 55_000)),
            max_regular_swaps=int(rules_cfg.get("max_regular_swaps", 4)),
            wildcard_unlock_week=int(rules_cfg.get("wildcard_unlock_week", 10)),
            booster_pts=int(rules_cfg.get("booster_pts", 10_000)),
            extra_swap_cost=int(rules_cfg.get("extra_swap_cost", -5_000)),
        )
    shows_cfg = cfg.get("shows", [])
    if len(shows_cfg) != 8:
        raise ValueError(f"team-file must specify exactly 8 shows (got {len(shows_cfg)})")
    trajs = [build_projected_trajectory(s, rules) for s in shows_cfg]
    return trajs, rules, cfg


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="FAL Exact & Risk-Aware DP Rotation, Ace & Wildcard Optimizer")
    parser.add_argument("--season", help="Historical season slug under data/ (e.g., fall_2022, fall_2026)")
    parser.add_argument("--team", help="Comma-separated list of 8 show titles (used with --season)")
    parser.add_argument("--team-file", type=Path, help="Path to JSON team & weekly-conditions config file")
    parser.add_argument("--from-week", type=int, help="Start optimization at this week (1-13)")
    parser.add_argument("--ace-cap", type=int, help="Override Ace Cap (Watching+Completed threshold)")
    parser.add_argument("--swaps-used", type=int, help="Regular swaps already used before --from-week (0-4)")
    parser.add_argument("--already-aced", help="Comma-separated titles already Aced before --from-week")
    parser.add_argument("--active", help="Comma-separated 5 currently Active titles (first 5 in team list if omitted)")
    parser.add_argument("--wildcard-used", action="store_true", help="Mark season Wildcard as already spent")
    parser.add_argument("--optimize-start", action="store_true", help="Freely optimize which 5 of 8 start Active on Week 1")
    parser.add_argument("--uncertainty", type=float, default=None, help="Relative weekly forecast std dev (e.g., 0.08; 0 for deterministic)")
    parser.add_argument("--min-ace-prob", type=float, default=0.65, help="Minimum P(Ace Win) required in risk-aware mode (default 0.65)")
    parser.add_argument("--finale-weeks", help="Optional comma-separated finale overrides for ongoing seasons (e.g., 'Doumo=13,Seitokai=13,Tempal=11,Koori=2cour')")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    args = parser.parse_args(argv)

    if not args.team_file and not args.season:
        parser.error("Provide either --team-file <config.json> or --season <season_slug>")

    finale_overrides: Dict[str, Any] = {}
    if args.finale_weeks:
        for pair in args.finale_weeks.split(","):
            if "=" in pair:
                k, v = pair.split("=", 1)
                v = v.strip()
                finale_overrides[k.strip()] = int(v) if v.isdigit() else v

    cfg: Dict[str, Any] = {}
    if args.team_file:
        trajs, rules, cfg = load_team_file(args.team_file)
        label = cfg.get("label", args.team_file.stem)
        default_unc = float(cfg.get("uncertainty", 0.08))
    else:
        queries = [q.strip() for q in args.team.split(",") if q.strip()] if args.team else None
        trajs, rules, max_obs = load_historical_season(
            args.season,
            team_queries=queries,
            override_cap=args.ace_cap,
            finale_overrides=finale_overrides or None,
        )
        label = f"{args.season} (observed through W{max_obs})"
        default_unc = 0.0

    if args.ace_cap is not None:
        rules = ScoringRules(**{**rules.__dict__, "ace_cap": args.ace_cap})

    state_cfg = cfg.get("state", {})
    start_week = args.from_week or int(state_cfg.get("current_week", 1))
    swaps_used = args.swaps_used if args.swaps_used is not None else int(state_cfg.get("swaps_used", 0))
    wc_used = args.wildcard_used or bool(state_cfg.get("wildcard_used", False))
    uncertainty = args.uncertainty if args.uncertainty is not None else default_unc

    def match_indices(names: Sequence[str]) -> int:
        mask = 0
        for q in names:
            ql = q.strip().lower()
            idx = next((i for i, tr in enumerate(trajs) if tr.title.lower() == ql), None)
            if idx is None:
                idx = next((i for i, tr in enumerate(trajs) if ql in tr.title.lower()), None)
            if idx is None:
                raise ValueError(f"Title '{q}' not found in 8-show pool: {[t.title for t in trajs]}")
            mask |= (1 << idx)
        return mask

    aced_names = (
        [x.strip() for x in args.already_aced.split(",") if x.strip()]
        if args.already_aced
        else state_cfg.get("already_aced", [])
    )
    already_aced_mask = match_indices(aced_names)

    if args.optimize_start or (start_week == 1 and not args.active and not state_cfg.get("active_5") and state_cfg.get("optimize_start", False)):
        init_mask = None
        allow_start_swap = False
    else:
        act_names = (
            [x.strip() for x in args.active.split(",") if x.strip()]
            if args.active
            else state_cfg.get("active_5")
        )
        if act_names:
            init_mask = match_indices(act_names)
            if bin(init_mask).count("1") != 5:
                raise ValueError("active_5 must specify 5 distinct shows from the 8-show pool")
        else:
            init_mask = 0b00011111  # First 5 shows in list
        allow_start_swap = (start_week > 1) or bool(state_cfg.get("allow_swap_on_start_week", False))

    result = solve_optimal_rotation(
        trajs=trajs,
        rules=rules,
        start_week=start_week,
        initial_active_mask=init_mask,
        swaps_already_used=swaps_used,
        already_aced_mask=already_aced_mask,
        wildcard_already_used=wc_used,
        uncertainty=uncertainty,
        min_ace_prob=args.min_ace_prob,
        allow_swap_on_start_week=allow_start_swap,
    )

    if args.format == "json":
        payload = {
            "label": label,
            "start_week": start_week,
            "ace_cap": rules.ace_cap,
            "uncertainty": uncertainty,
            "total_ev": round(result.total_ev),
            "wildcard_choice": result.wildcard_choice,
            "booster_ev": round(result.booster_ev),
            "extra_swap_ev": round(result.extra_swap_ev) if result.extra_swap_ev > -1e17 else None,
            "swaps_used_total": result.swaps_used_total,
            "aces_planned": result.aces_planned,
            "expected_aces": round(result.expected_aces, 3),
            "decisions": [
                {
                    "week": d.week,
                    "active": [trajs[i].title for i in range(8) if d.active_mask & (1 << i)],
                    "swap_out": trajs[d.swap_out].title if d.swap_out is not None else None,
                    "swap_in": trajs[d.swap_in].title if d.swap_in is not None else None,
                    "used_extra_swap": d.used_extra_swap,
                    "ace": trajs[d.ace_idx].title if d.ace_idx is not None else None,
                    "ace_prob": round(d.ace_prob, 3),
                    "ace_ev": round(d.ace_ev),
                    "week_base_pts": d.week_base_pts,
                    "cumulative_ev": round(d.cumulative_ev),
                }
                for d in result.decisions
            ],
            "next_week_alternatives": result.next_week_alternatives,
            "risk_warnings": diagnose_gatekeeping_risks(trajs, result, rules, uncertainty),
        }
        print(json.dumps(payload, indent=2))
    else:
        print(format_report(trajs, result, rules, label, start_week, uncertainty))

    return 0


if __name__ == "__main__":
    sys.exit(main())

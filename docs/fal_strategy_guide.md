# Fantasy Anime League (FAL) — Pre-Season & In-Season Strategy Guide

> **Source Distilled:** Moozooh's [*A Comprehensive Guide to Fantasy Anime League*](https://moozooh.notion.site/A-Comprehensive-Guide-to-Fantasy-Anime-League-e1082528f076426ca4f19aecca212c5b) (last major update Oct 2024, seasonal data tracked through Spring 2026), adapted with Winter 2027 rule parameters (`55,000` Ace threshold, no published restricted-pool cap as of Dec 13, 2026).

---

## 1. Core Meta Reality: What Actually Wins FAL

While the official rules estimate a ~50/20/15/15/10/−10 split across categories, real top-10 competitive meta data (e.g., Spring 2023 baseline) shows:
- **Audience (`Watching` + `Completed`) is king (~48–50% direct weight, even higher indirectly):** Larger audiences also drive more **Episode Discussion** posts, more **Favorites**, and higher MAL visibility (snowballing onto the front-page Top Airing chart). Even a 1-episode viewer counts as `Watching`.
- **Rating (~20–25%) is audience-independent:** Worth `175 pts` per `0.01` above `6.00` on Weeks 3/7/10 and `350 pts` per `0.01` in Week 13. High-rated niche shows (`8.3+`) make premier **Week 10/13 tactical swaps**.
- **Aces (`+75,000` each) make or break Top-10 finishes:** Since Aces were buffed to `75,000` points (up to 8 possible = `600,000` points), missing even **one** Ace can knock a #1 contender out of the Top 10.
- **Episode Discussions (~15–19%) & Favorites (~15%):** Discussions reward mystery, romance/love-polygon drama, high-stakes mind games, and controversy. Favorites reward passionate pre-existing fanbases and breakout finales, but beware pre-season bot inflation (MAL admins occasionally purge botted favorites mid-season).
- **Drops (−7% to −10%):** Largely negligible early on; become punishing in **Weeks 8, 11, and especially Week 13** (`-8` pts per drop).

---

## 2. Pre-Season Drafting Heuristics: PTW Totals vs. Velocity

Start serious tracking **5–6 weeks before the season begins** (sampling consistently, ideally aligned with Sunday 22:00 UTC).

### A. Plan-to-Watch (PTW) Totals (Non-Sequels)
| PTW Tier (by Registration Lock) | Interpretation & Expected Conversion |
| :--- | :--- |
| **`60,000+` PTW** | **Prime Carry.** Very safe bet for a regular new show. *(Add `+10k–20k` buffer if announced `>1.5–2+ years` ago, stuck in development hell, or adapting dormant source material—older PTW goes stale.)* |
| **`50,000–59,999` PTW** | **Safe Pick / Carry.** Almost always reaches the Ace cap and delivers reliable audience points. |
| **`40,000–49,999` PTW** | **Short-list Cutoff.** Average non-sequels convert **~200%** of starting PTW into season-end audience (`40k PTW -> ~80k` expected, `~45k+` worst case). Strong candidate to clear Winter 2027's **`55,000`** Ace cap. |
| **`<40,000` PTW** | Only draft if **PTW growth velocity**, **pre-air favorites**, **source/studio pedigree**, or **dark-horse signals** strongly justify a Filler / Tactical Swap / Dark Horse slot. |

### B. PTW Growth Velocity (Often MORE Important Than Raw PTW)
Raw PTW rewards early announcement age; **velocity** measures active seasonal hype right before airing.
- **Mandatory Watchlist Triggers:** Never ignore a show gaining **`2,000+ PTW/week` for 3 consecutive weeks**, or **`5,000+ PTW` in any single week**.
- **Carry Velocity Signal:** **`>10,000` PTW gained in the final 2 weeks** before registration deadline (or airing, whichever comes first), or **`15,000+` PTW** over the broader pre-season tracking window.
- **Filler Velocity Signal:** **`>=8,000` PTW gained over the final 3–4 weeks** before deadline, combined with balanced stats and low in-genre competition.
- **Fading Hype Warning:** A show with high cumulative PTW from an announcement 1.5–2+ years ago that adds `<1,000` PTW/week in December is a classic **stale-hype trap**—discount its PTW heavily.

### C. Pre-Airing Favorites & `fav_to_ptw_ratio`
- **High-Favorites Benchmark:** **`600+` pre-airing favorites** signals strong Week 12/13 Favorites value and dedicated core hype (note: scales strongly with established manga/LN fanbases and announcement lead time, weakly for anime originals).
- **Tracking Cadence:** Check favorites growth **2–3 days after major PVs** to distinguish genuine hype spikes from dormant backlog interest.
- **`fav_to_ptw_ratio` Signal:** Elevated pre-air `favorites / plan_to_watch` indicates a passionate core fanbase (good for Favorites & Discussion stability), **provided** it isn't caused by bot accounts (verify organic trailer/Reddit/community buzz before trusting an anomalous spike).

---

## 3. Sequel vs. Non-Sequel Ceilings, Floors & Behavior

Sequels obey fundamentally different math because new viewers must watch prior seasons first.

| Metric | Non-Sequels (New IP) | Sequels / Spin-Offs |
| :--- | :--- | :--- |
| **Week 6 Conversion (% of start PTW)** | **~140% – 150%** | **~60%** |
| **Season-End Conversion (% of start PTW)** | **>200%** (Dark horses: **300% – 700%+**) | **<100%** (rarely >120% even with recency bias) |
| **Ace Cap Likelihood** | `40k+` PTW usually caps; `50k+` almost always caps | `<70k` PTW sequels often **fail to cap** (at 70k cap; adjust proportionally for Winter 2027's **55k** cap—sequels below ~55k–60k PTW still carry flat-curve cap risk) |
| **Growth Curve Shape** | Steep early surge + viral upside | Flatter, front-loaded, highly predictable |
| **Drop Risk** | Higher variance; sensitive to Ep 1–3 reception | **Lower drop rates** (filter effect gets stronger each season) |

### Sequel Evaluation Rules
1. **Hard Ceiling Check:** A sequel's audience ceiling is bounded by total users who **Completed** the previous season. **Avoid sequels whose previous season has `<150,000` Completed users** (require even more if the prequel is several years old).
2. **Natural ~30% Per-Season Attrition:** Expect roughly a **30% audience drop-off** per season (e.g., `100k` completions on S1 -> `~70k` on S2, compounding into S3/S4).
3. **4th+ Seasons:** Generally avoid for Active carry slots unless the new entry has **`600+` pre-air favorites**, the prior season scored **`8.2+`** (making it a strong Bench tactical swap for Weeks 12/13), or earlier seasons were blacklisted.
4. **Weekly Floor Check:** Track weekly **Completed-only gain** on the previous season right before the new season starts—this approximates the sequel's minimum weekly new-audience floor.
5. **Quality Disqualifier:** Eliminate sequels to poorly received shows (**prequel rating `<7.00`** AND **`>=10%` drop rate**).

---

## 4. Premiere Week Placement (Active 5 vs. Bench 3) & Roster Construction

### A. Premiere Timing Rules (Critical for Winter 2027)
- **Optimal Premiere Window:**
  - **Just before Registration Lock (`Jan 1–3, 2027`):** Goldmine—you can actually watch Episode 1 and inspect animation, pacing, and initial MAL reception before locking your team on **Jan 3 at 22:00 GMT**.
  - **Mid-Week 1 (`Jan 4–10, 2027`):** Ideal for a big Carry—reduces the risk of accidentally crossing the `55,000` Ace cap before Week 1 ends while capturing full Week 1 Watching points.
  - **Staggering Two Mega-Carries:** Ideally one premieres in **Week 1** and one in **early Week 2** (`Jan 11–14`) so they don't gatekeep each other's Aces.
- **Late Premieres (`Week 2` late or `Week 3+`, i.e., `>= Jan 18`):**
  - Score `0` Watching points until they air, fall off seasonal watchers' radars, and make **poor Carries** (harder to hit the `55,000` cap in time).
  - **Never** leave a Week 2 or Week 3+ premiere sitting idle in Active 5 during Week 1 if a Week 1 starter can sit there—unless you are intentionally protecting swap budget or avoiding Ace gatekeeping.
  - **Week 5 DQ Trap:** Anything delayed past **Feb 7, 2027** gets permanently disqualified with zero replacement.

### B. Active 5 vs. Bench 3 Starting Strategies
1. **Role Priority (Low optimization):** Start 5 Carries (or all Carries + top Filler). Preserves swaps, but late-starting shows score `0` in Week 1 and fast Carries may gatekeep each other's Aces.
2. **Date Priority (Medium optimization):** Put the 5 earliest-airing shows in Active 5 to farm Week 1 Watching & Week 2 Ep 1 Discussion. **Danger:** Burns limited swaps early (you only get **4 free swaps** all season!), which can be fatal in the `75k` Ace meta.
3. **Ace Priority (High optimization — Recommended):** Stagger activation of fast growers so Carries don't block each other from being Aced before crossing `55,000`.
   - **Golden Rules:** **Never bench more than 1 Carry at start** (too many lost weekly points), and **never bench your fastest-growing Carry**.
   - **Remember:** Swaps ARE available in **Week 1** (despite misleading text on older registration screens).

### C. Team Slot Archetypes (`?c?f?t?d`)
- **Carry (`4–5` slots):** High PTW & velocity; primary goal is to reach the `55,000` Ace cap within the first ~2 months. If a mega-carry grows too fast to be Aced, **still draft it and sacrifice the Ace**—audience scaling over 13 weeks dwarfs a single 75k Ace.
- **Filler (`1–2` slots):** Active slot #5 bridge (`>=8k` PTW gain in last 3–4 weeks, solid floor, low genre competition); holds points until swapped out for a surging Dark Horse or late-season Ace Carousel.
- **Tactical Swap (`1–2` slots, usually Bench):** High expected rating (**`8.3+`** target; **`8.25+`** prequel/manga or **`8.40+`** LN rating) and/or **`600+` pre-air favorites** saved for **Weeks 10/12/13** (especially Week 13's 2x Score & Favorites). **Crucial:** Must remain **below the `55,000` Ace cap** until swapped in so you get a free `+75,000` Ace on its swap week!
- **Dark Horse (`0–2` slots; `3+` is reckless):** Necessary to win #1 / Top 10. Only draft a Dark Horse if its realistic ceiling makes it **at least your 4th-best show** (not 5th/6th). Look for strong staff/studios, non-idol music hooks, mystery/misdirection in PVs, or breakout source buzz.

**Proven Balanced Roster Templates:**
- **Tightrope Walker (`4c 2f 1t 1d`):** Balanced upside + Ace flexibility.
- **Bench Value Maximizer (`4c 1f 2t 1d`):** Heavy Week 12/13 Score/Favorites firepower.
- **Believer (`4c 2f 0t 2d`):** High-ceiling Dark Horse hunting.
- **Savvy Beginner (`5c 2f 1t 0d`):** High floor, lower variance.

---

## 5. Episode Count, Finale Timing & Multi-Cour Strategy

- **Hard Filter — Shorts & Mini-Series:** Eliminate shows with **`<10` episodes** or **`<20` minutes/episode**; compressed runtimes historically fail across Watching, Discussion, and Favorites.
- **Optimal 1-Cour Finale Window:**
  - **Best finale timing:** **Saturday or Sunday of Week 12** (**March 27–28, 2027**)—maximizes the finale completion spike, post-finale Favorites burst, and Week 12/13 Discussion multipliers. *(For ultra-high-discussion shows, mid-Week 12 can be even stronger.)*
  - **Early endings (Week 11 or earlier, `<= Mar 21`):** Miss Week 13's `2x` Episode Discussion (`+150`/user) and momentum.
  - **New Year's Preemption Trap (Dec 30–31):** Broadcasts scheduled right on Dec 30/31 frequently get skipped, losing discussion weeks.
  - **Recap / Break Weeks:** Cut episode discussion by **~25–40%** in the affected window and are devastating if they push a 12-episode finale past the Week 12/13 cutoffs.
- **2-Cour / Multi-Cour Shows:**
  - **Drawback:** Lack the massive 1-cour finale completion/favorites surge during the 13-week FAL window (penalized **`+3`** in Moozooh's restricted-pool penalty rubric).
  - **Upside:** Beat early-ending 1-cour shows on longevity through Week 13, and typically gain a modest **Week 12–13 catch-up bump (up to `+25%` over prior week's gain)** as viewers finish 1-cour shows.
  - **Action item for pre-season research:** Whenever `episodes` is unknown/null on MAL, check official announcements, Blu-ray listings, and reliable leakers (e.g., `SugoiLITE`) to determine whether a contender is 1-cour (11–13 eps), 2-cour (22–26 eps), or split-cour!

---

## 6. Drop Risk, Rating Rebounds & Finale Transitions

- **Post-Finale Completion Surge:** Once MAL flips a finished show's status to `Finished Airing`, `Watching + Completed` both count—triggering a **250% to 500%** spike over the prior week's audience growth (smaller percentage for mega-hits, bigger for dark horses).
- **Post-Finale Favorites Surge:** **`+20%` to `+150%`** of average weekly favorites gain for regular shows; up to **`+500%+`** for dark horses.
- **MAL's 20% Episode Cutoff Rating Rebound:** MAL excludes scores from users who dropped a show after watching **`<20%` of its total episodes** once the show finishes airing. Consequently, well-made 1-cour shows that suffered heavy early episode 1–2 drops often experience a **`+0.30+` score rebound** right before Week 13 (worth `+10,500+` extra pts in Week 13 alone!), whereas overhyped/declining shows slide downward.
- **Production Delay / Indefinite Hiatus Catastrophe:** Delays destroy Episode Discussion points, can turn weekly Watching growth **negative** (users move to On-Hold/Dropped), and ruin Week 12/13 value. Always audit studio/director workload and production-committee crunch rumors pre-draft.

---

## 7. Ace Planning & Wildcard Execution (Winter 2027: 55k Cap)

- **Core Ace Rules & Gatekeeping:**
  - Worth **`+75,000`** (`-5,000` on miss or if the show crosses **`55,000`** `Watching + Completed` before Sunday 22:00 GMT).
  - **Never delay an available Ace** on an Active show without a concrete reason—it may cap early or require swapping out.
  - **Always finalize Ace picks on Sunday** close to the 22:00 GMT cutoff so you don't accidentally Ace a show that crosses `55,000` mid-week.
  - **Gatekeeping Trap:** An Active show that you *already Aced* (but which is still under `55,000`) will **block** all weaker uncapped Active shows from being eligible Aces until it either caps above `55,000` or gets benched!
- **Adapting to Winter 2027's Lower `55,000` Cap:**
  - Compared to past `65k–80k` seasons, a **`55,000` cap** makes Winter 2027 play **faster** for top carries (they cross `55k` sooner, possibly as early as Week 1–2!).
  - **Fast-Season Playbook:** Plan your Active 5 so fast carries either get Aced in Week 1 before crossing `55k`, OR accept that mega-carries cap quickly and pivot early (Weeks 2–6) into an **Ace Carousel** once 4 Active slots are capped.
  - **Ace Carousel (Weeks 8–13, or earlier if 4 shows cap):** Once **4 Active shows exceed `55,000`**, *any* uncapped show swapped into the 5th Active slot automatically wins the Ace (`+75,000`) that exact same week—even with negative points!
  - **Swap Budget Math:** With 4 free swaps (+1 optional Extra Swap wildcard), you can swap out at most **2 un-Aced shows** if aiming for all 8 Aces.
  - **Slow-Season Fallback ("Ace Sandwich"):** If only 2–3 shows cap early, pair capped shows with 1–2 weak "bottom bread" anchors so your target uncapped show cleanly outscores them.
- **Wildcard Discipline (Week 10+):**
  - **Extra Swap (`-5,000` direct, `-15,000` opportunity cost vs. Booster):** Highest-EV option *only* if the extra swap nets **`>15,000` points** (e.g., unlocking an extra `75,000` Ace or a huge Week 13 Tactical Swap). Use all 4 regular swaps first (cannot use Regular Swap + Extra Swap in the same week).
  - **Booster (`+10,000`):** Default fallback; hold until **Week 13** once certain no extra swap is needed.
  - **Bombers (`-5,000` self / `-20,000` rival):** Almost always mathematically inferior—nets at most `+5,000` over Booster against a single rank neighbor while handing `+5,000` relative points to the rest of the leaderboard and risking a miss if ranks shift.

---

## 8. Restricted Pool / Top-Carry Comparison Rubric

If MAL publishes a restricted pool on December 14 (or when choosing between close top-tier Carry candidates), apply Moozooh's penalty rubric (**lowest penalty wins**):
- **Sequel:** `+2` pts (`+1` per additional season beyond S2, max `5`).
- **PTW Deficit:** `+1` pt per full `10,000` PTW behind the top candidate (max `5`).
- **Favorites Deficit:** `+1` pt per `400` pre-air favorites behind the top candidate (max `3`).
- **Low Source Rating:** `+1` pt if `<8.00`; `+2` total if `<7.50`.
- **Low Prequel Rating (sequels):** `+1` pt if `<8.00`; `+2` total if `<7.50`.
- **Suboptimal Premiere:** `+1` pt if outside optimal window (`<=24h` before lock through `>=24h` before end of Week 1), `+2` per full week away (max `5`).
- **Episode/Cour Length:** **`+3` pts if 2-cour**. For 1-cour: `+1` pt if finale is outside optimal Week 12 window (`+/-48h` of Week 12 end), `+2` extra if `>1` full week off.
- **Stale Sequel:** `+3` pts if expected deadline PTW is `>=10,000` below the season's Ace cap (`55,000`) AND prior season aired `>1` year ago.

---

## 9. Genre, Production & Licensing Red Flags

### Genre Pitfalls
- **Chronic Underperformers:** Horror (rarely breaks out without elite production + secondary hook), Idols / VTubers (high fan rating cannot overcome small audience), Boys' Love, Girls' Love, and non-VN Video Game adaptations.
- **High-Variance Traps:**
  - **Isekai / Reincarnation:** Saturated every season (5–15 titles)—draft at most the **top 1–2**; reverse-isekai performs better on average.
  - **Romcoms & Ecchi Comedies:** Notorious second-half Drop/Rating collapses despite massive pre-season PTW; heavy in-genre cannibalization funnels viewers to only the top 2–3 titles.
  - **CGDCT / Slice-of-Life:** Typically capped in a mid-audience corridor (`<70k–80k`, `<8.00`); breakout exceptions (*Bocchi the Rock*) require extraordinary production/word-of-mouth.
  - **Sports / Shoujo / Josei:** Niche unless backed by mega-popular source material or high-stakes thriller framing.
  - **Full-3D / Heavy CGI:** Strong MAL audience stigma (only **Orange** and **ufotable** consistently clear it).

### Production & Streaming Signals
- **Judge the Specific Production Line, Not Just the Studio Name:** Multi-line studios (Madhouse, A-1 Pictures, J.C. Staff, CloverWorks, MAPPA) vary dramatically by director, chief animation director, and producer line.
- **PV Health Check:** Early, frequent PVs showing footage beyond Episode 1–2 indicate a healthy schedule. Negative community reactions to stiff animation/CGI in trailers reliably translate into weak Week 3 ratings and heavy Week 8–13 drops.
- **Streaming Platform Boost:** **Netflix** provides the largest audience lift (Amazon Prime also helps casual reach); **Crunchyroll** ensures stable weekly simulcast pacing for mid-tier shows; **unlicensed** shows relying on fansubs/MTL suffer delayed schedules, lower scores, and higher drop rates—wait for licensing news before committing.

# Fantasy Anime League (FAL) — Winter 2027 Rules & Schedule

> **Source:** [MyAnimeList Fantasy Anime League — Winter 2027 Rules](https://fal.myanimelist.net/winter_2027/rules)
> **Verified:** December 13, 2026 (UTC)
> **Official Eligible Anime List Status:** **LIVE / OPEN** (verified December 13, 2026 UTC on `https://fal.myanimelist.net/winter_2027`). **67 eligible titles**, **3 blacklisted titles**, **0 restricted titles** (no restricted pool!), and **55,000** Ace cap. Registration closes **January 3, 2027 at 22:00 GMT**. Official eligibility overrides are synced in `data/winter_2027/fal_official_overrides.json`.

---

## 1. Season Dates & Weekly Cutoff Times

All weekly scoring snapshots and deadlines occur every **Sunday at 22:00 GMT (UTC)** (Monday **07:00 JST**; GMT/UTC does **not** observe Daylight Saving Time).

| Milestone | Date & Time (GMT / UTC) | Equivalent (JST) | Notes |
| :--- | :--- | :--- | :--- |
| **Registration Opens** | **2026-12-14 01:00 GMT** | 2026-12-14 10:00 JST | Homepage countdown also notes `2026-12-13 22:00 GMT` pre-open timer |
| **Registration Closes** | **2027-01-03 22:00 GMT** | 2027-01-04 07:00 JST | Hard team lock before Play Week 1 begins |
| **Week 1 Points Awarded** | **2027-01-10 22:00 GMT** | 2027-01-11 07:00 JST | First weekly scoring snapshot |
| **Week 5 Disqualification Cutoff** | **2027-02-07 22:00 GMT** | 2027-02-08 07:00 JST | Shows not airing by Week 5 are disqualified |
| **Wildcards Unlock (Week 10)** | **2027-03-14 22:00 GMT** | 2027-03-15 07:00 JST | Wildcards become usable in Week 10 |
| **Game Ends (Week 13)** | **2027-04-04 22:00 GMT** | 2027-04-05 07:00 JST | Final week (2x multipliers on most categories) |

*(Note: Official Event Rules Section 03 on the MAL site has a minor copy-paste header typo reading "Fall 2026" directly above these Winter 2027 dates. The Winter 2027 dates above are the official schedule.)*

---

## 2. Week-by-Week Calendar & Premiere Boundaries

FAL Winter 2027 runs for **13 weeks** (13 consecutive Sundays from **Jan 10, 2027** to **Apr 4, 2027**, each cutting off at **22:00 GMT**).

### Premiere Week Classification (Used by Automated Tracking)
Because weekly scoring snapshots run at **Sunday 22:00 GMT (= Monday 07:00 JST)**, a Japanese TV broadcast dated on or before a Sunday airs prior to that week's cutoff:

| FAL Premiere Bucket | Broadcast Premiere Date (`aired_from`, ISO) | Scoring Impact |
| :--- | :--- | :--- |
| **`Week 1`** | `<= 2027-01-10` (includes early Jan 1–3 pre-lock premieres & Jan 4–10 premieres) | Earns Watching points starting **Week 1** (Jan 10 cutoff) and full Week 2 Episode Discussion credit |
| **`Week 2`** | `2027-01-11` to `2027-01-17` | Scores `0` in Week 1 (not aired yet); begins earning Watching points in **Week 2** (Jan 17 cutoff). Often ideal to start on Bench or stagger with Week 1 carries |
| **`Week 3+`** | `>= 2027-01-18` (Sub-weeks: Wk 3 `Jan 18–24`, Wk 4 `Jan 25–31`, Wk 5 `Feb 1–7`; `> 2027-02-07` risks **Week 5 DQ**) | Misses 2+ weeks of early Watching/Discussion accumulation; high opportunity cost in Active slots |
| **`TBA`** | Unknown date or month-only date (day not yet confirmed on MAL) | Monitor announcements; do not assume Week 1 until exact broadcast date is confirmed |

### Full 13-Week Scoring Schedule (All Cutoffs Sunday 22:00 GMT)

| Week | Snapshot Date (22:00 GMT) | Watching / Completed | Episode Discussions | Score | Dropped | Favorites | Special Notes |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | 2027-01-10 | `+0.50` | — | — | — | — | Aces & Swaps open |
| **2** | 2027-01-17 | `+0.25` | `+75` (all posts) | — | — | — | First discussion tally |
| **3** | 2027-01-24 | `+0.50` | — | `+17,500×(s−6)` | — | — | First score tally |
| **4** | 2027-01-31 | `+0.25` | `+75` (prev 2 wks) | — | `-4` | — | First drop penalty |
| **5** | 2027-02-07 | `+0.50` | — | — | — | `+15` | First favs tally; **unaired DQ deadline** |
| **6** | 2027-02-14 | `+0.25` | `+75` (prev 2 wks) | — | — | — | Midpoint benchmark |
| **7** | 2027-02-21 | `+0.50` | — | `+17,500×(s−6)` | — | — | Second score tally |
| **8** | 2027-02-28 | `+0.25` | `+75` (prev 2 wks) | — | `-4` | — | Drops start hurting |
| **9** | 2027-03-07 | `+0.50` | — | — | — | `+15` | Second favs tally |
| **10** | 2027-03-14 | `+0.25` | `+75` (prev 2 wks) | `+17,500×(s−6)` | — | — | **Wildcards unlock** |
| **11** | 2027-03-21 | `+0.50` | — | — | `-4` | — | Early 1-cour finales |
| **12** | 2027-03-28 | `+0.25` | `+75` (prev 2 wks) | — | — | `+15` | **Optimal 1-cour finale window** |
| **13** | 2027-04-04 | `+0.50` | **`+150`** (prev 1 wk) | **`+35,000×(s−6)`** | **`-8`** | **`+30`** | **Season finale (2x non-watching categories)** |

---

## 3. Scoring Formula & Weights

Only anime on your **Active team (5 slots)** score points each week. Bench anime (3 slots) score `0` points during the season.

### Automatic Weekly Categories

1. **Users Watching / Completed (Every Week):**
   - **Odd weeks (1, 3, 5, 7, 9, 11, 13):** `+0.5` points per MAL user listing the anime as `"Watching"` or `"Completed"`.
   - **Even weeks (2, 4, 6, 8, 10, 12):** `+0.25` points per MAL user listing the anime as `"Watching"` or `"Completed"`.
   - If the anime has **not aired yet**, this value is assumed to be `0`.
   - *(Operational detail: while an anime is airing, MAL primarily reflects `Watching`; once finished airing, `Watching + Completed` both count.)*
2. **Episode Discussions (Weeks 2, 4, 6, 8, 10, 12, 13):**
   - **Weeks 2, 4, 6, 8, 10, 12:** `+75` points per unique user who writes one or more forum posts in each official episode discussion thread during the previous **2 weeks** (Week 2 counts all posts up to cutoff).
   - **Week 13:** `+150` points per unique user post in the previous **1 week**.
3. **Score (Weeks 3, 7, 10, 13):**
   - **Weeks 3, 7, 10:** `+17,500 × (score - 6.00)` points (negative if score `< 6.00`).
   - **Week 13:** `+35,000 × (score - 6.00)` points.
4. **Dropped Users (Weeks 4, 8, 11, 13):**
   - **Weeks 4, 8, 11:** `-4` points per MAL user listing the anime as `"Dropped"`.
   - **Week 13:** `-8` points per MAL user listing the anime as `"Dropped"`.
5. **Favorites (Weeks 5, 9, 12, 13):**
   - **Weeks 5, 9, 12:** `+15` points per MAL user who has added the anime to Favorites.
   - **Week 13:** `+30` points per MAL user who has added the anime to Favorites.

### Player Action Categories

6. **Aces (Any Week, Weeks 1–13):**
   - Declare **1 Active anime** as your Ace in any week; takes effect at the Sunday 22:00 GMT tally.
   - Each anime on your roster can be declared an Ace **at most once** per season.
   - **Winter 2027 Ace Threshold: `55,000` combined `Watching + Completed` users.**
     - Once an anime passes `55,000` in `Watching + Completed`, it is **no longer eligible** to be an Ace.
     - Eligible Ace determination ignores capped anime: the **highest-scoring uncapped Active anime** on your team that week is the valid Ace target.
   - **Points:**
     - **`+75,000` points** if your declared Ace is the highest-scoring eligible (uncapped) Active anime on your team that week.
     - **`-5,000` points** if your declared Ace does not collect the most points among uncapped Active anime that week **OR** has exceeded the `55,000` `Watching + Completed` threshold at cutoff.

7. **Wildcards (Available Week 10–13, Usable Once per Season):**
   - **Booster:** `+10,000` points added directly to team score.
   - **Extra Swap:** `-5,000` points; immediately swap one Active anime with one Bench anime (provides a 5th swap beyond the 4 regular swaps; cannot be used in the same week as a regular swap).
   - **Bomber (Up):** `-5,000` points to yourself; `-20,000` points removed from a team equal to or above you in rank.
   - **Bomber (Down):** `-5,000` points to yourself; `-20,000` points removed from a team equal to or below you in rank.

### Approximate Category Weight Distribution (Official Rules Benchmark)
Based on the average of the top 20 anime from the prior season, assuming 5 successful Aces:
- **Users Watching:** `+50%`
- **Score:** `+20%`
- **Episode Discussions:** `+15%`
- **Favorites:** `+15%`
- **Aces:** `+10%`
- **Dropped:** `-10%`

---

## 4. Team Construction, Active/Bench & Swap Rules

- **Roster Size:** **5 Active** anime + **3 Bench** anime (**8 titles total**), locked by **January 3, 2027 at 22:00 GMT**.
- **Active vs. Bench:** Only the 5 Active anime score weekly points. Bench anime earn `0` points, **except** in the event of a 1st-place tie at season end (total hypothetical season points of Bench anime serve as tiebreaker).
- **Swaps:**
  - Swapping exchanges 1 Active anime with 1 Bench anime.
  - **1 swap per week**, available beginning **Week 1** of the FAL season.
  - **Maximum 4 regular swaps** across the 13-week season (up to **5 total** if using the `Extra Swap` wildcard in Weeks 10–13).
- **Disqualification & Special Cases:**
  - **Week 5 Airing Rule:** If a rostered anime has **not begun airing by Week 5** (`2027-02-07 22:00 GMT`), it is disqualified, stops earning points, and **cannot be replaced**.
  - **Database Removal:** If an anime's MAL database entry is deleted after the season starts, it is disqualified without replacement.
  - **Fair Play:** Multi-accounting, automated entry submission, or score manipulation results in disqualification and potential MAL account ban.

---

## 5. Winter 2027 Anime Eligibility Rules

### Official Rules Page Criteria (`/winter_2027/rules`)
- **Format Eligibility:**
  - **TV** seasonal premieres are the core eligible pool.
  - **OVAs, Movies, and Specials** are **NOT eligible**.
  - **ONAs (Verified Live on Registration Page):**
    - **Officially ELIGIBLE ONAs (3):** *Guimi Zhi Zhu: Wu Mian Ren Pian* (`63632`, *Lord of Mysteries Season 2*), *Doukyo Shiteiru Kensei no Onna Shishou...* (`63350`), and *Hagure Idol: Jigoku-hen* (`65326`).
    - **Officially EXCLUDED ONAs / Shorts / Removed Titles:** *The One Piece* (`57557`), *Spirit Circle* (`65323`, removed due to Dec 27 7-episode drop), *Everyday Host (Zoku-hen)* (`63035`), *Atashin'chi Next 3rd Season* (`65451`), *Yami Shibai 18* (`65692`), and *Cardfight!! Vanguard: Veil Lift* (`65644`). *(Note: `Karada ni Ii Otoko` `65325`, which premiered Dec 11, 2026, is also included.)*
- **Explicitly Ineligible (Blacklisted) Winter 2027 Titles:**
  The following titles are **not eligible** due to exceptionally high popularity or unique broadcast circumstances:
  1. ***Sekai Saikou no Ansatsusha, Isekai Kizoku ni Tensei suru Season 2*** (*The World's Finest Assassin Gets Reincarnated in Another World as an Aristocrat Season 2*)
  2. ***Mashle: Sanma Taisou Shinkakusha Saishuu Shiken-hen*** (*Mashle: Magic and Muscles — Final Exam Arc / Season 3*)
  3. ***Shangri-La Frontier: Kusoge Hunter, Kamige ni Idoman to su 3rd Season*** (*Shangri-La Frontier Season 3*)
- **Restricted Pool ("Max 2 from list"):**
  - **NONE (`0` restricted titles)** — verified live after registration opened on `https://fal.myanimelist.net/winter_2027` and `/winter_2027/myteam`. Teams have unrestricted roster construction across all 67 eligible titles.

### Practical / Historical MAL Eligibility Conventions (For Pre-Registration Filtering)
The official `/winter_2027/rules` page does not print explicit numeric cutoffs for episode duration or continuing series, leaving the final pool to the registration page. Based on historical FAL administration and MAL database conventions, our automated tracker uses these flags (without silently deleting borderline shows):
- **New Winter 2027 premieres only:** Carryover/continuing multi-cour shows that started in Fall 2026 or earlier are ineligible (unless a distinct Winter 2027 database entry is listed on the registration page).
- **Episode length / Shorts:** Full-length TV episodes (~20–24 min) are standard; short-form anime (`< 15–20 min/ep`) or `< 10` episodes are frequently omitted from FAL or are non-competitive, so they are flagged in `eligibility_note` for manual confirmation.
- **ONAs:** Flagged as `borderline` (`fal_eligible=True` with an `ONA — verify on FAL registration page` note, or `False` for clearly non-seasonal/short ONAs) until cross-checked against the live December 14 registration page.
- **Premiere window:** Shows known to premiere after **Week 5 (2027-02-07)** face automatic Week 5 disqualification and are flagged accordingly.

---

## 6. Prizes (Winter 2027)

| Rank / Category | Prize | Winners |
| :--- | :--- | :---: |
| **1st – 10th** | 1-Year MAL Supporter | 10 |
| **11th – 50th** | 3-Month MAL Supporter | 40 |
| **51st – 100th** | 1-Month MAL Supporter | 50 |
| **Random Draw\*** | 1-Month MAL Supporter | 100 |
| **All Participants** | FAL Participation Badge on MAL Profile | All |

*\*Random draw selects 100 participants outside the top 100 who used at least one Ace or Swap during the event.*

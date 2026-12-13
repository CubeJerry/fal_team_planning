# Fantasy Anime League — Historical Calibration Playbook (2022–2026)

*Empirical reference synthesized from 10 shared FAL Google Drive trackers (Fall 2022, Spring 2023, Fall 2023, Winter/Spring/Summer/Fall 2025, Winter/Spring/Fall 2026). Designed to be read by daily pre-season and in-season Gemini Scheduled Actions to ground projections and draft decisions.*

---

## 1. Multi-Year Macro Shift (2022 → 2026)

MAL seasonal Watching+Completed (W+C) volume on eligible FAL titles has compressed substantially since 2023, which fundamentally changes how FAL points are won.

| Season | Week | Eligible Titles | ≥ 50k W+C | ≥ 60k W+C | ≥ 80k W+C | Top-5 Median W+C | Top-10 Median W+C | Sequel Conv. | Non-Sequel Conv. |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Spring 2023 | W13 | 25 | 18 | 14 | 10 | 185,965 | 141,582 | 0.86× | 2.13× |
| Fall 2023 | W13 | 32 | 13 | 11 | 9 | 119,943 | 99,143 | 1.00× | 1.69× |
| Winter 2025 | W13 | 44 | 8 | 5 | 1 | 65,038 | 59,471 | 0.90× | 1.84× |
| Spring 2025 | W13 | 62 | 10 | 9 | 4 | 82,574 | 72,532 | 0.86× | 1.62× |
| Summer 2025 | W13 | 64 | 11 | 10 | 7 | 114,691 | 93,484 | 0.90× | 1.57× |
| Fall 2025 | W13 | 63 | 6 | 5 | 2 | 79,937 | 57,961 | 1.11× | 1.48× |
| Winter 2026 | W13 | 46 | 6 | 5 | 3 | 80,430 | 64,478 | 0.92× | 2.41× |
| Fall 2026 | W11 | 58 | 6 | 1 | 0 | 55,347 | 51,172 | 0.70× | 1.60× |

### Rule & Meta Evolution
- **Scoring formula adjustments:** Between Fall 2022 and Fall 2023–2026, Discussion multipliers moved from `100 / 200` to `75 / 150` and Score multipliers from `20,000 / 40,000` to `17,500 / 35,000` (with Watching `0.50 / 0.25` and Dropped `-4 / -8` remaining stable).
- **Ace cap compression:** The Ace W+C threshold stepped down from `85k` (Fall 2022) → `80k` (2023) → `60k` (2025–Winter 2026) → `50k` (Fall 2026) as MAL watching totals declined ~55–65% from 2023 peaks.
- **Strategic takeaway:** Because raw Watching volume is much smaller in 2025–2026 than in 2022–2023 while Score multipliers remain large (`17.5k` in W3/W7/W10 and `35k` in W13), **Score and low Drop rates now carry far more relative weight**. Example: *Ikoku Nikki* (Winter 2026, 8.83 score, only 43.3k Watching) finished **#5 overall (494k pts)** ahead of shows with nearly double its audience; *Koori no Jouheki S2* (Fall 2026, 8.42 score) led the field despite trailing *Tempal* and *Hotaru* in Watching.

---

## 2. Pre-Season Conversion Priors (Week 0 PTW → Final Watching)

Across **187 eligible titles** (8 seasons, 2023–2026, Week 0 PTW ≥ 15,000):

| Category | Sample Size | Median Conversion | IQR (25th–75th) | Typical Range / Edge Cases |
| --- | ---: | ---: | ---: | --- |
| **Sequels** | 57 | **0.88×** | 0.73× – 1.11× | Long-gap or cooling sequels frequently drop to **0.20×–0.60×** |
| **Non-Sequels** | 130 | **1.70×** | 1.19× – 2.39× | Breakouts regularly reach **2.2×–5.3×** |

### Archetypes & Examples
- **Sequel Traps (high PTW, low conversion):**
  - *Tantei wa Mou, Shindeiru. S2* (Fall 2026): `58.4k PTW → 12.3k W` (**0.21×**, Score 6.82)
  - *Tensei shitara Ken deshita II* (Fall 2026): `95.9k PTW → 37.6k W` (**0.39×**, Score 7.48)
  - *Fumetsu no Anata e S3* (Fall 2025): `96.9k PTW → 44.5k W` (**0.46×**, Score 7.79)
  - *Kikansha no Mahou S2* (Fall 2026): `46.1k PTW → 23.4k W` (**0.51×**, Score 6.94)
  - *Tokyo Revengers: Santen Sensou-hen* (Fall 2026): `63.0k PTW → 37.0k W` (**0.59×**, Score 7.82)
- **Non-Sequel Breakouts (modest PTW, massive multiplier):**
  - *Tempal: Item no Chikara* (Fall 2026): `12.4k PTW → 65.7k W` (**5.32×**, Score 7.71)
  - *Yuusha Party wo Oidasareta Kiyoubinbou* (Winter 2026): `16.7k PTW → 80.4k W` (**4.82×**, Score 6.64 — high volume, watch drop risk)
  - *Yuusha-kei ni Shosu* (Winter 2026): `51.6k PTW → 176.4k W` (**3.42×**, Score 8.19 — #1 overall)
  - *Seihantai na Kimi to Boku* (Winter 2026): `27.7k PTW → 90.0k W` (**3.25×**, Score 8.34 — #3 overall)
  - *Zenshuu.* (Winter 2025): `24.5k PTW → 64.0k W` (**2.62×**, Score 7.60 — #5 overall)

---

## 3. Pre-Season Leading Indicators

### A. Final-Two-Week PTW Growth Velocity (Week −2 → Week 0)
- **Sequels** typically crawl at **+11% to +18%** in the final two weeks before premiere (most fans already added them months earlier).
- **Non-sequel breakouts** accelerate sharply at **+32% to +48%** in the final two weeks (e.g., *Witch Watch* +48%, *Zenshuu.* +47%, *Lazarus* +46%, *Kowloon Generic Romance* +44%).
- **Rule of thumb:** Flag any non-sequel with > +25–30% 14-day PTW growth or rapidly accelerating daily PTW adds after PVs/trailers drop.

### B. Pre-Season Favorites / PTW Ratio (`Fav / PTW`)
Across all 187 titles:
- **High (> 0.8%):** Median Watching conversion **1.51×** (Median Score 7.33)
- **Mid (0.3% – 0.8%):** Median Watching conversion **1.44×** (Median Score 7.30)
- **Low (< 0.3%):** Median Watching conversion **1.21×** (Median Score 7.45)
- **Rule of thumb:** High `Fav/PTW` is a **viewer conversion & engagement signal** (passionate source fanbases show up to watch), *not* a guaranteed Score shield—poor adaptations still crater in Score and Dropped even with huge favorites. Always evaluate **studio, director, and PV quality** separately for Score risk.

### C. The Drop-Rate Cliff Below Score 7.5
Across 288 shows with ≥ 10k Watching:

| Final Score Tier | Sample Size | Median Drop Rate (`Dropped / Watching`) | 75th Percentile |
| --- | ---: | ---: | ---: |
| **8.00+** | 37 | **2.00%** | 2.86% |
| **7.50 – 7.99** | 60 | **3.81%** | 5.76% |
| **7.00 – 7.49** | 79 | **6.76%** | 10.00% |
| **< 7.00** | 112 | **10.82%** | 15.15% |

- **Rule of thumb:** Drop penalties (`-4` in W4/W8/W11, `-8` in W13; `-20` cumulative) turn sub-7.0 shows into traps unless they are short-term early-week W+C rentals swapped out before Week 4/8/13.

---

## 4. Winter Season Premiere-Week Dynamics

Winter seasons behave differently from Spring, Summer, and Fall because Japanese New Year broadcasts push many headline premieres into **Jan 8–19 (Week 2 or Week 3)**:

- **Spring / Summer / Fall (2025–2026):** Only **1 to 3** of the Top-8 FAL finishers started in Week 2+.
- **Winter 2025:** **5 of the Top 8** (*Sakamoto Days*, *100 Kanojo S2*, *My Happy Marriage S2*, *Hanako-kun S2*, *I Have a Crush at Work*) premiered in Week 2+.
- **Winter 2026:** **4 of the Top 8** (*Seihantai na Kimi to Boku*, *Fire Force S3 P2*, *Shibou Yuugi*, *Mato Seihei S2*) premiered in Week 2+.

**Drafting implication:** Never waste an Active 5 slot in Week 1 on a show airing in Week 2/3 when you can stash Week 2+ anchors on **Bench 3**, harvest Week 1 Watching points with an early-January premiere (Jan 1–7), and execute planned Week 2 swaps.

---

## 5. Historical Prequel Track Records Relevant to Winter 2027

Direct prequel performance from the 2023–2026 trackers:

| Winter 2027 Contender | Prequel Season | Prequel W0 PTW → Final W | Final Score | Dropped (% of W) | FAL Takeaway |
| --- | --- | --- | ---: | ---: | --- |
| **Mashle S3** | Spring 2023 (S1) | 84.4k → 210.2k (2.49×) | 7.59 | 8,467 (4.0%) | Proven volume + safe drop profile; check blacklist/restricted status. |
| **Shangri-La Frontier S3** | Fall 2023 (S1) | 25.6k → 109.0k (4.25×) | 7.98 | 2,990 (2.7%) | Elite low-drop retention & strong score floor; 2-cour episode count check is key. |
| **Sakamoto Days S2** | Winter 2025 (S1) / Summer 2025 (P2) | 108.4k → 209.2k / 85.6k → 108.6k | 7.62 → 7.92 | 9,286 (4.4%) → 1,292 (1.2%) | Strong retention & rising score in Part 2; Jan 19 start = Bench/late-swap planning. |
| **Marriagetoxin S2** | Spring 2026 (S1) | — → 113.1k | 7.55 | 7,947 (7.0%) | Strong audience, slightly elevated drop rate; Jan 5 start gives Week 1 Active value. |
| **Isekai de Cheat Skill S2** | Spring 2023 (S1) | 55.0k → 145.1k (2.64×) | **6.38** | 11,091 (7.6%) | Classic low-score/high-drop trap; avoid for late-season score weeks. |
| **Kuroiwa Medaka S2** | Winter 2025 (S1) | 27.5k → 48.8k (1.77×) | **6.58** | 5,978 (**12.3%**) | Severe drop-rate red flag + sub-7 score. |
| **One Punch Man 3 Part 2** | Fall 2025 (Part 1) | 253.4k* → 144.6k | **4.75** | 27,716 (**19.2%**) | Catastrophic Score & Dropped profile; avoid unless staff/production drastically changes. |

*\*Blacklisted in Fall 2025; numbers shown from end-of-season tracker snapshot.*

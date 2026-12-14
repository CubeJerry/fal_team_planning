# Fantasy Anime League (FAL) — Empirical Modeling & Historical Calibration Playbook

*Evergreen quantitative and qualitative modeling reference derived from **17 consecutive seasons** of MyAnimeList Fantasy Anime League & FakeFAL longitudinal data (**Fall 2022 – Fall 2026**, stored in `data/<season_slug>/`). Season-agnostic by design: apply these models, scaling laws, and rubrics to **any** upcoming FAL season.*

> **Dataset Coverage:** 17 archived/tracked seasons (`fall_2022` through `fall_2026`), spanning `15` full 13-week completed seasons (11 Official FAL + 4 FakeFAL), `1` partial-start Official season (`spring_2026`, W3–W13), and `1` in-progress Official season (`fall_2026`, through W11). Over **780 eligible seasonal anime** and **11,000+ weekly snapshots** (`shows.csv`, `history.csv`, `fal_weekly.csv`).

---

## 1. Multi-Year Macro Shift & Point-Share Regime Change (2022 → 2026)

MyAnimeList seasonal `Watching + Completed` (`W+C`) volume on FAL-eligible anime compressed by **~55–65%** between 2022–2023 and 2025–2026, while FAL's `Score` multipliers (`17,500` in W3/W7/W10; `35,000` in W13) remained fixed and `Discussion` scales sub-linearly with audience size. **That structural compression permanently inverted how FAL championships are won.**

### Complete 17-Season Macro Table

| Season | Format | Coverage | Ace Cap | Eligible | ≥ Cap | ≥ 50k W+C | ≥ 80k W+C | Top-5 Med W+C | Top-10 Med W+C | Seq Conv. | Non-Seq Conv. |
| :--- | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Fall 2022** | Official | W1–W13 | 85,000 | 44 | 6 | 15 | 7 | 151,775 | 104,585 | — | — |
| **Winter 2023** | FakeFAL | W0–W13 | 85,000 | 50 | 10 | 22 | 13 | 127,070 | 96,237 | 0.72× | 2.05× |
| **Spring 2023** | Official | W−1–W13 | 80,000 | 25 | 10 | 18 | 10 | 185,965 | 141,582 | 0.78× | 2.31× |
| **Summer 2023** | Official | W−4–W13 | 75,000 | 25 | 4 | 13 | 2 | 79,031 | 69,659 | 0.83× | 1.36× |
| **Fall 2023** | Official | W−4–W13 | 80,000 | 32 | 9 | 13 | 9 | 119,943 | 99,143 | 1.01× | 1.67× |
| **Winter 2024** | Official | W−4–W13 | 65,000 | 34 | 10 | 14 | 6 | 110,409 | 83,176 | 0.69× | 1.76× |
| **Spring 2024** | Official | W−4–W13 | 70,000 | 38 | 7 | 13 | 7 | 98,848 | 87,513 | 0.67× | 1.51× |
| **Summer 2024** | FakeFAL | W−4–W13 | 60,000 | 41 | 12 | 13 | 8 | 112,709 | 91,489 | 0.69× | 1.81× |
| **Fall 2024** | Official | W−4–W13 | 60,000 | 44 | 7 | 16 | 2 | 77,662 | 64,123 | 0.69× | 1.61× |
| **Winter 2025** | FakeFAL | W−4–W13 | 55,000 | 44 | 6 | 8 | 1 | 65,038 | 59,471 | 0.85× | 1.81× |
| **Spring 2025** | Official | W−4–W13 | 55,000 | 62 | 9 | 10 | 4 | 82,574 | 72,532 | 0.96× | 1.61× |
| **Summer 2025** | Official | W−1–W13 | 70,000 | 64 | 8 | 11 | 7 | 114,691 | 93,483 | 0.87× | 1.70× |
| **Fall 2025** | Official | W0–W13 | 60,000 | 63 | 5 | 6 | 2 | 79,937 | 57,961 | 1.11× | 1.48× |
| **Winter 2026** | FakeFAL | W0–W13 | 45,000 | 46 | 9 | 6 | 3 | 80,430 | 64,478 | 0.92× | 2.41× |
| **Spring 2026** | Official | W3–W13 | 55,000 | 64 | 8 | 8 | 4 | 99,953 | 68,880 | — | — |
| **Summer 2026** | FakeFAL | W0–W13 | 50,000 | 57 | 8 | 8 | 1 | 58,502 | 56,522 | 1.04× | 1.99× |
| **Fall 2026** | Official | W−1–W11 | 50,000 | 58 | 6 | 6 | 0 | 55,347 | 51,172 | 0.70× | 1.26× |

*(Note: `Seq Conv.` / `Non-Seq Conv.` = median `Final W+C / Week 0 PTW` for eligible titles with `W0 PTW ≥ 10,000`. Eligible pool sizes expanded in 2025–2026 as FAL loosened restrictions and added more borderline TV/ONA entries, while the number of ≥80k W+C blockbusters shrank from 9–13/season in 2023 to 0–4/season in 2025–2026.)*

### The Structural Point-Share Regime Shift (Full 13-Week Seasons Only, Eligible Top-10)

| Era (Full W13 Seasons) | Avg Top-10 Total Pts | Watching % | Score % | Discussion % | Favorites % | Dropped % | Week 13 Share % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **2023** *(Spr / Sum / Fall)* | 806,920 | **53.7%** | 19.5% | 16.4% | 18.9% | −8.4% | 20.5% |
| **2024** *(Win / Spr / Sum / Fall)* | 543,673 | 53.2% | 28.6% | 15.9% | 11.5% | −9.2% | 22.5% |
| **2025** *(Win / Spr / Sum / Fall)* | 486,358 | 50.6% | 32.0% | 15.9% | 9.7% | −8.2% | 22.1% |
| **2026** *(Win / Sum full W13)* | 476,100 *(Top-5: 577,834)* | **46.0%** | **34.8%** | **18.1%** | **8.1%** | **−7.0%** | **24.4%** *(Top-5: 24.9%)* |

### Four Non-Negotiable Macro Takeaways for Any Modern Season
1. **Score (`34.8%`) + Discussion (`18.1%`) = `52.9%` now beats Watching (`46.0%`).** Outdated FAL guides still quote the official rules' legacy benchmark (`50% Watching / 20% Score / 15% Discussion / 15% Favorites`). That ratio is from 2022–2023. Today, an elite-scoring, high-discourse 45k-watcher show routinely outscores a mediocre 85k-watcher show (e.g., *Ikoku Nikki* in Winter 2026: 8.83 score, 43.3k W+C, 1.64× discussion → **#5 overall at 494k pts**).
2. **Favorites collapsed by more than half (`18.9% → 8.1%`).** Do not over-draft a show solely for pre-season Favorites unless it is an all-time masterpiece (`8.5+` score) where Favorites surge late.
3. **Week 13 alone delivers nearly a quarter (`24.4%–24.9%`) of a Top-10 show's entire season score.** Your Week 13 Active 5 roster—and keeping at least 1–2 swaps for late-season optimization—is worth more than Weeks 1–3 combined.
4. **The Ace Cap auto-scales to ~`7–9` capping shows per season.** Notice across all 17 seasons, even as the Ace Cap fell from `85,000 → 45,000–55,000`, the count of eligible shows hitting the cap stays remarkably steady at **6 to 10 shows per season** (median **8**). Always normalize pre-season PTW against *that season's Ace Cap* (`W0_PTW / Ace_Cap`), not fixed raw numbers.

---

## 2. Model 1 — Pre-Season Audience (`W13 Watching`) & Ace Cap Probability

### A. Sequel vs. Non-Sequel Conversion Distributions (`n = 461` Eligible W13 Shows, `W0 PTW ≥ 10k`)

| Category | `n` | p10 | p25 | **Median** | **Modern Median (2025–26)** | p75 | p90 | Strategic Behavior |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Sequels** | 80 | 0.55× | 0.66× | **0.85×** | **0.99×** | 1.08× | 1.29× | **High floor, hard ceiling.** Fans already added PTW months early; rarely explodes beyond 1.3×, and long-gap or cooling sequels collapse to **0.20×–0.60×**. |
| **Non-Sequels** | 381 | 0.88× | 1.21× | **1.75×** | **1.83×** | 2.53× | 3.40× | **Fat right tail.** Seasonal discovery, clips, and Week 1 word-of-mouth regularly drive breakouts to **2.5×–5.3×**. |

**Classic Sequel Traps (`<0.60×` conversion):** *Tantei wa Mou, Shindeiru. S2* (`58.4k → 12.3k`, **0.21×**), *Tensei shitara Ken deshita II* (`95.9k → 37.6k`, **0.39×**), *Fumetsu no Anata e S3* (`96.9k → 44.5k`, **0.46×**), *Kikansha no Mahou S2* (`46.1k → 23.4k`, **0.51×**), *Tokyo Revengers: Santen Sensou-hen* (`63.0k → 37.0k`, **0.59×**).
**Classic Non-Sequel Breakouts (`>2.6×` conversion):** *Tempal: Item no Chikara* (`12.4k → 65.7k`, **5.32×**), *Yuusha Party wo Oidasareta Kiyoubinbou* (`16.7k → 80.4k`, **4.82×** — high volume, high drop trap), *Yuusha-kei ni Shosu* (`51.6k → 176.4k`, **3.42×**), *Seihantai na Kimi to Boku* (`27.7k → 90.0k`, **3.25×**), *Zenshuu.* (`24.5k → 64.0k`, **2.62×**).

### B. Pre-Season Log-Linear Regression Model for Final Watching (`W13 W+C`)

Fitted on eligible shows with complete pre-season velocity (`W−2` and `W0`):

```math
\ln(\widehat{W}_{13}) = \beta_0 + \beta_1 \ln(\mathrm{PTW}_0) + \beta_2\,\mathbb{I}(\text{Sequel}) + \beta_3\,\mathrm{Vel}_{2\mathrm{w}} + \beta_4 \ln\left(\frac{\mathrm{Fav}_0}{\mathrm{PTW}_0}\right) + \beta_5\,\mathbb{I}(\text{PremWk} \ge 2)
```

where `Vel_2w = (PTW_0 − PTW_-2) / PTW_-2` is the fractional PTW growth over the final 14 days before Week 0.

| Model Fit | `n` | `R²` | MedAPE | `β₀` | `β₁` (`ln PTW₀`) | `β₂` (Sequel) | `β₃` (`Vel₂w`) | `β₄` (`ln Fav/PTW`) | `β₅` (W2+ Prem) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **All Seasons (2023–2026)** | 259 | 0.595 | 28.3% | +0.791 | +0.939 | −0.387 | **+1.416** | +0.031 | −0.086 |
| **Modern Era (2025–2026)** | 65 | **0.645** | **25.3%** | +0.340 | +0.922 | −0.310 | **+2.458** | +0.042 | −0.075 |

**Key quantitative takeaways:**
- **Final 2-week velocity (`Vel_2w`) is the single strongest pre-season breakout signal**, and its predictive slope nearly doubled in 2025–2026 (`+1.416 → +2.458`).
- **`Fav/PTW` is a weak standalone conversion predictor (`+0.031` once velocity is controlled for).** High `Fav/PTW` confirms a loyal source fanbase (higher W0 floor, slight engagement bump), *not* a Score shield—bad adaptations still tank even with high pre-season favorites.

### C. Final-Two-Week Velocity Lookup Table (Non-Sequels, `n = 220`)

| 14-Day PTW Velocity (`W−2 → W0`) | Median Conversion (`W13 / W0 PTW`) | Probability of Breakout (`≥ 2.5×`) | Actionable Signal |
| :--- | ---: | ---: | :--- |
| **`< 15%`** *(Stalled)* | **0.83×** | 10.0% | Dead hype / announcement-only PTW; downgrade aggressively. |
| **`15% – 25%`** *(Sluggish)* | **1.35×** | 7.7% | Below-average discovery; likely capped at mid-tier. |
| **`25% – 35%`** *(Normal)* | **1.34×** | 5.5% | Standard seasonal baseline; rely on quality/genre signals. |
| **`35% – 50%`** *(Accelerating)* | **1.81×** | 23.5% | Strong PV/marketing momentum; prime sleeper/Ace candidate. |
| **`≥ 50%`** *(Surging)* | **2.72×** | **52.3%** | **Breakout alert.** Over half of these titles convert at ≥2.5×—audit studio/staff immediately to separate genuine hits from drop-rate bombs! |

*(Sequels normally crawl at `+11% to +18%` in the final 2 weeks because returning viewers added them months earlier; for sequels, track **time-since-previous-cour**, **prior season completion/score**, and **studio continuity** instead of raw `Vel_2w`.)*

### D. Normalized Ace Cap Hit Probability & Cap-Week Matrix (Season-Agnostic)

Normalize every contender's `W0 PTW` by the current season's official **Ace Cap** (`Ratio = W0_PTW / Ace_Cap`):

| Category | `W0_PTW / Ace_Cap` | Prob. of Capping (W1–W13) | Median Cap Week (if capped) | Prob. Capping by `≤ W2` (Danger!) | Ace Planning Strategy |
| :--- | :--- | ---: | :---: | ---: | :--- |
| **Non-Sequel** | `< 0.35×` | 6.4% | W12 | 0.0% | Safe mid/late-season Ace (W5–W12) if it breaks out. |
| **Non-Sequel** | `0.35× – 0.55×` | 25.5% | W11 | 0.0% | **Prime W3–W9 Ace target**; high ceiling, low early-cap risk. |
| **Non-Sequel** | `0.55× – 0.75×` | **50.0%** | **W8** | ~2% | **Ace early (W1–W5)** before mid-season cap. |
| **Non-Sequel** | `0.75× – 1.00×` | **52.4%** | **W3** | **9.5%** | **Must Ace in W1 or W2** if Active; high W3 cap risk. |
| **Non-Sequel** | `≥ 1.00×` | **90.9%** | **W3** | **27.3%** | **W1 Ace ONLY** (or accept non-Ace carry role); >1-in-4 cap by W2! |
| **Sequel** | `< 0.55×` | **0.0%** | — | 0.0% | Never caps; safe late-season Ace (W7/W10/W13 Score weeks). |
| **Sequel** | `0.55× – 0.75×` | 8.3% | W12 | 0.0% | Very safe Ace through W10. |
| **Sequel** | `0.75× – 1.00×` | 26.7% | W10 | 0.0% | Safe W1–W7 Ace; monitor pace after W6. |
| **Sequel** | `≥ 1.00×` | **47.8%** | **W8** | **0.0%** | Unlike non-sequels, huge sequels almost never cap in W1–W2; ideal **W1–W5 Ace**! |

*(Reminder: A successful Ace pays **`+75,000` pts**, while a failed/capped Ace costs **`−5,000` pts** — an **`80,000`-point swing**. Never gamble an Ace on a `≥ 0.75×` Non-Sequel after Week 2 without verifying live `Watching + Completed` velocity vs. the cap.)*

---

## 3. Model 2 — The Discussion Forecasting Framework (Quantitative + Qualitative)

Episode Discussions are the **hardest FAL category to forecast** because they do not scale linearly with popularity, can explode for a single episode or burn hot all season *even on badly rated shows*, and are almost completely uncorrelated with pre-season MAL counts once audience size is controlled for. Yet in modern FAL, Discussion represents **18.1% of Top-10 points** (`~85k–140k` pts for elite shows) and creates a **`~78,000`-point swing** between high-discourse and dead-zone shows of identical audience size.

### A. The Sub-Linear Power Law (`n = 536` Full-W13 Shows, `R² = 0.651`)

Cumulative 13-week unique episode-discussion posts (`All_Disc`) follow a tight **sub-linear power law** with `Watching + Completed`:

```math
\widehat{\mathrm{AllDisc}}_{\text{baseline}} = 0.870 \times W_{13}^{0.621}
```

Because the exponent is `0.621` (well below `1.0`), **small/mid-audience shows generate far more discussion per watcher (`DPK` = Discussion per 1,000 watchers) than mega-popular shows**:

| Final `W+C` (`W13`) | Baseline `All_Disc` | Baseline `DPK` | Expected Disc FAL Pts (`×80.2`) | High-Disc `1.6×` Pts | Dead-Zone `0.6×` Pts | Spread (Same Audience!) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **20,000** | 408 | 20.4 | 32,700 | 52,300 | 19,600 | **+32,700** |
| **40,000** | 627 | 15.7 | 50,300 | 80,500 | 30,200 | **+50,300** |
| **60,000** | 806 | 13.4 | 64,600 | 103,400 | 38,800 | **+64,600** |
| **100,000** | 1,107 | 11.1 | 88,800 | 142,100 | 53,300 | **+88,800** |
| **150,000** | 1,425 | 9.5 | 114,300 | 182,900 | 68,600 | **+114,300** |

*Empirical verification (`≥ 40k W+C` eligible shows):* High-Disc (`≥ 1.5×` baseline) earn median **`114,412` Disc pts** vs. Average (`0.8–1.25×`) **`64,125`** vs. Low (`< 0.7×`) **`36,450`** — an empirical **`77,962`-point swing** (larger than an entire Ace!).

### B. The "Horseshoe" Regression Proof (`n = 536`, `R² = 0.752`)

Adding `Score`, `Drop Rate`, `Sequel`, and `Year` raises explanatory power from `R² = 0.651` to **`R² = 0.752`**:

```math
\ln(\mathrm{AllDisc}) = -0.652 + 0.638\ln(W_{13}) + \mathbf{0.333}(\text{Score} - 7.0) + \mathbf{0.0305}\cdot\text{DropRate (\%)} - 0.113\,\mathbb{I}(\text{Sequel}) + 0.061(\text{Year} - 2024)
```

**Look closely at the two bolded signs—BOTH are strongly positive:**
1. **`+0.333` per +1.0 MAL Score:** Masterpieces (`8.5` vs `7.0`) generate **~`1.65×` more discussion** at the same audience size.
2. **`+0.0305` per +1 percentage point of Drop Rate:** Trainwrecks with `18%` drop rates generate **~`1.58×` more discussion** than placid `3%` drop shows at the same score!
3. **`−0.113` Sequel Penalty (`~−11%`):** Returning sequels generate slightly *less* discussion per watcher than fresh non-sequels/originals unless a marquee plot climax or major production controversy hits.
4. **Why Pre-Season Numbers Alone Fail:** Pure pre-season metrics have **near-zero correlation** with the audience-adjusted Discussion Multiplier (`W0 Fav/PTW`: `r = +0.119`; `2-week PTW Velocity`: `r = −0.028`; `is_sequel`: `r = −0.048`). **You CANNOT predict the Discussion Multiplier from MAL stats alone—you MUST evaluate the anime's plot structure, source format, production profile, and narrative hooks.**

### C. Trainwreck Economics — Why the Two Ends of the Horseshoe Are Opposites in FAL Points

A common mistake is chasing "hate-watch" shows because their MAL episode threads are huge. Our 17-season dataset proves **hate-watch Discussion almost NEVER pays for its Drop penalties and Score losses**:

| Trainwreck Example (Season) | W13 Score | Drop % | Disc Mult | Disc Pts (`+`) | Drop Pts (`−`) | **Net (`Disc + Drop`)** | Strategic Verdict |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| *Saikyou no Ousama / TBATE* (Spr 25) | 6.05 | 15.1% | 1.28× | +95,700 | −198,532 | **−102,832** | Catastrophic trap (also ~0 Score pts) |
| *Suki na Ko ga Megane* (Sum 23) | 7.13 | 14.8% | 1.64× | +125,025 | −186,296 | **−61,271** | W2 Ep-1 outrage spike (`539`), then bled out |
| *Haite Kudasai, Takamine-san* (Spr 25) | 6.26 | 16.4% | 1.41× | +78,075 | −133,796 | **−55,721** | Heavy ecchi drop bleeding |
| *Metallic Rouge* (Win 24) | 6.50 | 20.0% | 1.58× | +71,850 | −102,868 | **−31,018** | Original mystery intrigue killed by 20% drop |
| *One Punch Man 3* (Fall 25) | **4.57** | 15.5% | **2.38×** | **+222,075** | **−222,624** | **−549** | #1 all-time disc mult, STILL net negative (+ **−125k** negative Score!) |

**Compare that to the "Cult / Divisive / Mystery Sweet Spot" (Mediocre `6.8–7.2` Score, Controlled `5–9%` Drop Rate):**
- *Kidou Senshi Gundam: GQuuuuuuX* (`7.10`, `5.2%` drop, `1.94×` disc): `+84,675` Disc vs `−21,804` Drop → **Net `+62,871`**!
- *16bit Sensation: Another Layer* (`6.99`, `8.7%` drop, `1.85×` disc): `+69,675` Disc vs `−30,840` Drop → **Net `+38,835`**!
- *Buchigire Reijou* (`6.87`, `6.8%` drop, `1.57×` disc): `+69,150` Disc vs `−30,572` Drop → **Net `+38,578`**!
- *Danjo no Yuujou wa Seiritsu suru?* (`6.68`, `8.3%` drop, `1.44×` disc): `+92,250` Disc vs `−75,752` Drop → **Net `+16,498`**!

> **Core Rule:** Only draft a high-discussion show if its **controversy/intrigue comes from the *plot, mystery, character drama, or shipping*** (which keeps viewers arguing without quitting, holding Drops `< 9%`), **NOT** from *animation collapse or unwatchable direction* (which sends Drops to `15–20%` and annihilates your Score). The only exception is a **Week 1–2 short-term rental** designed to harvest the Week 2 Discussion spike and swap out *before* Week 3 Score and Week 4 Drops hit.

### D. Qualitative Discussion Multiplier Rubric (`M_disc` = `0.50×` to `2.00×`)

Assign every pre-season contender a **Discussion Multiplier (`M_disc`)** by scoring its **Plot, Source Format, and Production DNA**:

| Tier & `M_disc` | Narrative & Production Archetypes | Historical Proof (Audience-Adjusted Mult / `DPK`) | Why MAL Forum Users Post Every Week |
| :---: | :--- | :--- | :--- |
| **Tier S**<br>**`1.55× – 2.00×`**<br>*(Discussion Monsters)* | 1. **Unspoiled Anime Originals** with weekly twists, sci-fi/mystery hooks, or auteur directors.<br>2. **Prestige / Character-Study Dramas & Music** with heavy thematic/subtext dissection.<br>3. **High-Stakes Mind Games / Death Games / Horror-Mystery** where each episode ends on a puzzle or cliffhanger.<br>4. **Controversial / Boundary-Pushing Cult Hits** (unusual premises, polarizing morality, meta-commentary). | *Dark Gathering* (`1.97×`), *Mushoku Tensei III* (`1.95×`), *Gundam: GQuuuuuuX* (`1.94×`, DPK 34.8), *Oniichan wa Oshimai!* (`1.93×`), *Toumei na Yoru* (`1.90×`), *Sousou no Frieren* (`1.85×`), *16bit Sensation* (`1.85×`), *Helck* (`1.75×`), *Bleach TYBW* (`1.74×`), *Yoru no Kurage* (`1.72×`), *BokuYaba S2* (`1.69×`), *Shibou Yuugi* (`1.66×`), *Mahou Shoujo ni Akogarete* (`1.66×`), *Ikoku Nikki* (`1.64×`), *Hibike! Euphonium 3* (DPK **45.5**), *Liar Game* (DPK **34.5**), *Needy Girl Overdose* (DPK **33.1**), *Shuumatsu Train* (DPK **32.6**), *Akiba Meido Sensou* (DPK **31.6**), *Girls Band Cry* (DPK **29.0**). | **No source-reader spoilers** (for originals), active weekly theorycrafting, intense character/moral debates, sakuga/direction breakdown essays, or obsessive niche fandoms where a huge fraction of viewers are active MAL forum regulars. |
| **Tier A**<br>**`1.15× – 1.50×`**<br>*(Strong Weekly Discourse)* | 1. **High-Tension Romcoms / Love Polygons / Relationship Progression** (especially shows with polarizing heroines or fast confession arcs).<br>2. **Sakuga-Driven Prestige Action** with famous directors/animators or major manga climax arcs.<br>3. **Genre-Subverting Fantasy / Dark Twists** (looks standard, turns dark/weird). | *Danjo no Yuujou* (`1.44×`), *Keikenzumi* (`1.41×`), *Atri* (`1.38×`), *Ookami to Koushinryou* (`1.19×`), *Dr. Stone: Science Future* (late-season `W12: 324`), *Re:Zero*, *Dandadan*. | Shipping wars, "best girl" debates, hype fight choreography breakdowns, and source-vs-anime adaptation comparisons. |
| **Tier B**<br>**`0.85× – 1.15×`**<br>*(Baseline)* | Standard well-executed shonen/seinen adaptations, episodic comedies, competent fantasy/adventure, typical sequels with steady fans. | Median seasonal show (`1.00×` of `0.870 × W^0.621`). | Normal episode reactions without strong theorycrafting hooks or debate catalysts. |
| **Tier C**<br>**`0.50× – 0.70×`**<br>*(Discussion Dead Zones)* | 1. **Generic Power-Fantasy / Cheat-Skill / Reincarnation Isekai** (predictable OP protagonist, zero narrative stakes).<br>2. **Casual / Mainstream "Netflix-Style" Action** dominated by passive/non-forum viewers.<br>3. **Zero-Friction Comfort SoL / CGDCT** without plot turns or shipping tension. | *Kikansha no Mahou* (`0.48×`), *Arifureta* (`0.51×`), *Seiken Gakuin* (`0.52×`), *Maougun Saikyou* (`0.53×`), *Kantei Skill* (`0.53×`), *Level 1 Unique Skill* (`0.54×`), *Hitoribocchi Isekai* (`0.56×`), *Jitsu wa Ore Saikyou* (`0.57×`), *Boushoku no Berserk* (`0.59×`), *Saikyou Onmyouji* (`0.61×`), *Lv2 Cheat* (`0.65×`), *Kimetsu Hashira Geiko* (`0.66×`), *Sakamoto Days* (DPK **6.5**), *Kaijuu 8-gou S2* (DPK **6.5**). | Everyone already knows the OP hero wins effortlessly; passive casual viewers watch on streaming and never open MAL forum threads. **Dock `0.55×–0.65×` automatically on generic isekai!** |

### E. Predicting Weekly Discussion Curves: 1-Episode Spikes vs. Sustained Engines

Across all 17 seasons, the median discussion decay curve relative to Week 2 (`100%`) is:

> **W2:** `100%` → **W4:** `73.4%` → **W6:** `63.1%` → **W8:** `59.9%` → **W10:** `58.3%` → **W12:** `71.1%` → **W13:** `18.7%` *(1-week window; **`55%+`** if Week 13 finale!)*

Every high-discussion show falls into one of **three temporal shapes**—recognizing the shape tells you *when* to hold it Active vs. swap it out:

1. **The 1-Episode Shock / Crash-and-Burn Spike (`W2 >> W6–W12`):**
   - *Examples:* *Uzumaki* (`W2: 659 → W4: 289 → W6: 49 → W8: 19`, **34.7× spike** — Ep 1 masterpiece hype followed by Ep 2 animation collapse), *Isekai Suicide Squad* (`W2: 345 → W10: 17`), *Suki na Ko ga Megane* (`W2: 539 → W6: 153` — GoHands Ep 1 dizzying camera work), *NieR:Automata* (`W2: 586 → W6: 15` — production delay hiatus).
   - *Pre-season warning signs:* 4-episode mini-series, notorious production-schedule leaks/rumors, avant-garde/gimmick studio styling, or "shock value Ep 1" premises without a multi-episode mystery engine.
   - *Tactic:* Never project W2 discussion linearly across the season; if a show's Ep 1/2 buzz is shock/outrage or delay-prone, swap out after W2.
2. **The Sustained Multi-Week Engine (Flat W2–W12):**
   - *Examples:* *Gundam: GQuuuuuuX* (`W2:103 → W4:183 → W6:144 → W8:119 → W10:128 → W12:156 → W13:148`), *16bit Sensation* (`149 → 97 → 87 → 126 → 123 → 143 → 102`), *Frieren*, *BokuYaba S2*, *Dark Gathering*.
   - *Pre-season indicators:* Weekly mystery box, episodic escalation, unspoiled original plot, or prestige romance/character arcs that build steadily toward a W12/W13 payoff.
   - *Tactic:* Core **Active 5 season-long hold**—especially deadly when paired with a **W13 Finale** (`150 pts/post`!).
3. **The Back-Loaded Climax Surge (Peaks W8–W12):**
   - *Examples:* *Bleach TYBW* (`W2: 29 → W6: 151 → W8: 724 → W10: 521`), *Dr. Stone: Science Future* (`W2: 74 → W10: 262 → W12: 324 → W13: 120`), *Helck* (`W2: 114 → W8: 247 → W10: 249`), *Atri* (`W2: 57 → W10: 133 → W12: 111`).
   - *Pre-season indicators:* Long-running shonen/manga arcs where the iconic fight/twist occurs in episodes 7–12, or slow-burn mysteries/tragedies whose tone flips mid-cour.
   - *Tactic:* Ideal **Bench → Active mid-season swap-in** (W5–W7) or late-season anchor.

### Quick 5-Question Pre-Season Discussion Checklist (For Any Show)
Ask these 5 questions during pre-season scouting (each "Yes" shifts `M_disc` by `+0.15×` to `+0.25×`; generic isekai starts at `0.60×`):
1. **Is it an unspoiled Anime Original or obscure-source mystery/thriller?** *(No manga readers spoiling twists = huge weekly theorycrafting.)*
2. **Does the plot hinge on weekly cliffhangers, mind games, moral dilemmas, or shipping tension?** *(Gives viewers something specific to argue about after every episode.)*
3. **Is it a prestige drama, music/band show, or cult-auteur production attracting heavy MAL forum regulars?** *(Massive `DPK` even at 25k–50k watchers.)*
4. **Is the adaptation faithful and competently produced (protecting against >12% Drops)?** *(Separates profitable discourse from net-negative trainwrecks.)*
5. **Does its final episode land in Week 13 (or is it a 2-cour show still airing a major climax in Week 13)?** *(Doubles finale Discussion from `75` to `150` pts/post!)*

---

## 4. Model 3 — Score Drift, The Drop-Rate Cliff & Week 13 Rebound

Across **634 seasonal titles** (`≥ 10k W+C`, 17 seasons), `Score` and `Dropped` are tightly coupled—and below `7.50`, Drop penalties accelerate non-linearly while scores bleed downward every week:

| Final Score Tier (`W13`) | `n` | Median Drop Rate (`Drop / W+C`) | 75th Pct Drop Rate | Median Score Drift (`W3 → W13`) | 10th / 90th Pct Drift | Cumulative Drop Penalty at `60k W+C` |
| :--- | ---: | ---: | ---: | ---: | :---: | ---: |
| **`8.00+`** *(Elite)* | 102 | **1.57%** | 2.64% | **+0.08** | −0.16 / +0.46 | **−14,200 pts** |
| **`7.50 – 7.99`** *(Strong)* | 134 | **4.13%** | 6.29% | **+0.01** | −0.28 / +0.28 | **−37,400 pts** |
| **`7.00 – 7.49`** *(Average)* | 168 | **7.51%** | 10.36% | **−0.06** | −0.35 / +0.18 | **−68,000 pts** |
| **`6.50 – 6.99`** *(Danger)* | 136 | **9.77%** | 14.54% | **−0.13** | −0.51 / +0.12 | **−88,500 pts** |
| **`< 6.50`** *(Toxic)* | 94 | **13.68%** | 19.28% | **−0.34** | −0.75 / +0.05 | **−123,900 pts** |

### Why Score Gaps Compound Twice as Hard as They Look
Compare two shows with the **exact same `60,000` Watching**—one finishes at `8.20` and one finishes at `6.80` (a `1.40` score gap):
- **Score Points gap:** `87,500 × (8.20 − 6.80)` = **`+122,500` pts**
- **Drop Penalty gap:** `−14,200` vs `−88,500` = **`+74,300` pts**
- **Favorites gap** (`1.04%` vs `0.55%` fav rate × `65.4`): `+40,800` vs `+21,600` = **`+19,200` pts**
- **Discussion gap** (`+0.333` score slope, net of drop): **`+25,000` pts**
- **Total Quality Gap at IDENTICAL Audience Size: `~+241,000` FAL points!** That is equivalent to **`~70,000` extra Watching users**!

### The Week 12 → Week 13 MAL Finale Rebound
When an anime finishes airing, MAL removes ratings from users who dropped it before watching 20% of episodes, and binge-completers submit final scores + favorites:
- **Median W12 → W13 surge (`n = 544`):** Watching `+9.5%` (p75 `+13.1%`), Favorites `+6.3%` (p75 `+11.1%`).
- **Score Rebound (p90 = `+0.26`):** Shows with rocky starts and strong endings jump massively right in time for the **2× Week 13 Score multiplier (`35,000 × (S − 6)`)**—e.g., *Blue Lock vs. U-20 Japan* jumped **`6.67 → 7.33 (+0.66)`** in W13 (`+23,100` bonus W13 points!).
- **Tactical W13 Swap Economics (Modern 2024–2026, `n = 212` shows):**

| Show Score Tier in Week 13 | `n` | Median **W13 Alone** Total Pts | Med W13 Watching | Med W13 Score | Med W13 Disc | Med W13 Favs | Med W13 Drops |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Elite (`≥ 8.30`)** | 21 | **+158,431** | +38,629 | +86,450 | +16,050 | +28,590 | −8,968 |
| **Strong (`8.00 – 8.29`)** | 20 | **+121,291** | +30,885 | +72,275 | +11,325 | +15,000 | −8,672 |
| **Mid-Tier (`7.20 – 7.60`)** | 70 | **+67,374** | +20,216 | +49,175 | +6,675 | +9,495 | −19,568 |
| **Sub-7.00 (`< 7.00`)** | 101 | **+19,690** | +19,516 | +20,300 | +3,600 | +5,880 | **−31,328** |

> **Week 13 Swap Rule:** Swapping out a fading `< 7.00` show (`~20k` W13 EV) for an Elite `≥ 8.30` show (`~158k` W13 EV) on Week 13 nets **`+138,700` points in a single swap**—nearly double an Ace! Even upgrading a `7.40` mid-tier show to an `8.30+` elite show nets **`+91,000` points**. Always protect 1–2 swaps for Weeks 10–13!

---

## 5. Model 4 — Finale Timing & Calendar Seasonality

### A. Finale Timing Efficiency (`n = 302` Eligible Shows, `≥ 30k W+C`)

Contrary to legacy wisdom that "Week 12 finales are strictly optimal," our 17-season data reveals that in the modern **2× Week 13 Discussion (`150/post`) + Score (`35k`)** meta, **Week 13 Finales and 2-Cour shows produce the highest points-per-watcher**:

| Finale Window | Points per Final Watcher (`Pts / W13_W`) | Week 13 Share of Total Pts | Why It Performs This Way |
| :--- | ---: | ---: | :--- |
| **Early Finale (`≤ W11`)** *(10–11 eps / W1 start)* | **4.53** | 13.5% | **Avoid or swap out before W13!** Zero W13 finale discussion (`+150` wasted), early completion slowdown. |
| **Week 12 Finale** *(12 eps, W1 premiere)* | **5.73** | 16.7% | Solid baseline, captures W12 completion bump, but misses W13's `2×` finale discussion (`+150/post`). |
| **Week 13 Finale** *(12 eps W2 prem, or 13 eps W1 prem)* | **6.73** | **23.9%** | **Goldilocks zone!** Finale airs inside W13's 1-week `150/post` window, lifting effective discussion yield from `78.7 → 83.1` pts/post while triggering simultaneous Completion + Score Rebound + Fav surge! |
| **2-Cour / Still Airing in W13** *(22–26 eps)* | **7.03** | 20.7% | **Elite in modern meta!** Earns full W13 `150/post` episode discussion (often mid-season cour-1 climax in ep 12–13!), maintains rising W13 audience, and avoids early-finale drop-off. |

### B. Four-Season Calendar Seasonality (Top-8 Eligible Finishers' Premiere Week)

Japanese broadcast calendars vary systematically by quarter—adjust your **Active 5 vs. Bench 3** slot allocation to match the season you are drafting:

| Calendar Season | Top-8 Starting in **Week 1** | Top-8 Starting in **Week 2** | Top-8 Starting in **Week 3+** | Structural Cause & Roster Blueprint |
| :--- | :---: | :---: | :---: | :--- |
| **Winter** *(Jan)* | 58.3% *(4.7/s)* | **41.7%** *(3.3/s)* | 0.0% *(0.0/s)* | Japanese New Year specials push ~40% of headline premieres to **Week 2** (Jan 8–17). **Stash 2–3 W2 anchors on Bench**, run early-Jan W1 carries Active in Week 1, and plan immediate W2 swaps! *(Bonus: 12-ep W2 premieres get W13 finales!)* |
| **Spring** *(Apr)* | 65.6% *(5.2/s)* | 9.4% *(0.8/s)* | **25.0%** *(2.0/s)* | Major franchise premieres routinely stagger into mid/late April (**Week 3+**). Never burn Active slots on W3+ shows in W1–W2; stash on Bench and swap in once airing. |
| **Summer** *(Jul)* | **71.9%** *(5.8/s)* | 25.0% *(2.0/s)* | 3.1% *(0.2/s)* | Front-loaded early-July launch; Active 5 should almost always be 5 Week-1 starters. |
| **Fall** *(Oct)* | **70.8%** *(5.7/s)* | 20.8% *(1.7/s)* | 8.3% *(0.7/s)* | Heavily Week-1 front-loaded (early Oct); prioritize W1 starters Active and reserve Bench for 1–2 W2 heavyweights + high-upside sleepers. |

---

## 6. Model 5 — Unified Pre-Season Expected Value (EV) Drafting Formula

### A. Closed-Form 13-Week Active EV Equation (`MedAPE = 5.40%` on `n = 296` Modern 2024–2026 Shows)

For any eligible anime held **Active all 13 weeks** under modern FAL scoring weights (`Watching 0.50/0.25`, `Score 17.5k/35k`, `Discussion 75/150`, `Favorites 15/30`, `Dropped −4/−8`):

```math
\mathrm{EV}_{13\mathrm{w}} = \underbrace{k_W \cdot \widehat{W}_{13}}_{\text{Watching}} + \underbrace{87{,}500 \cdot \max(0, \widehat{S} - 6.0)}_{\text{Score}} + \underbrace{k_D \cdot \left(0.870 \cdot \widehat{W}_{13}^{0.621} \cdot M_{\text{disc}}\right)}_{\text{Discussion}} + \underbrace{65.4 \cdot \widehat{F}_{13}}_{\text{Favorites}} - \underbrace{15.1 \cdot \left(\widehat{W}_{13} \cdot d(\widehat{S})\right)}_{\text{Dropped}}
```

### Empirically Calibrated Parameters (`2024–2026` Full-W13 Dataset)

| Parameter | Empirical Value | How to Set Pre-Season |
| :--- | :--- | :--- |
| **`Ŵ₁₃`** *(Projected W13 W+C)* | From **Model 1** | `W0_PTW × conv` (Sequels: `0.85×–1.00×`, adjust down for multi-year gap; Non-Sequels: use `Vel_2w` tier from `0.83×` stalled → `2.72×` surging) or the log-linear regression. |
| **`k_W`** *(Watching yield)* | **W1 prem:** `3.52` (IQR `3.27–3.71`)<br>**W2 prem:** `3.34` (IQR `3.10–3.58`)<br>**W3+ prem:** `3.06` (IQR `3.06–3.33`) | Adjusts automatically for missed early odd/even weeks. *(If stashing a W2/W3 show on Bench and swapping in when it premieres, evaluate its **Active-weeks EV** + the W1 rental's points!)* |
| **`Ŝ`** *(Projected W13 Score)* | Qualitative + Prequel/Studio prior | Anchor to prequel MAL score (if sequel), studio/director track record, source rating (manga/LN score), and PV reception. Round to nearest `0.25–0.50` tier. |
| **`d(Ŝ)`** *(Drop Rate)* | `8.0+`: **1.6%** · `7.5–7.99`: **4.1%** · `7.0–7.49`: **7.5%** · `6.5–6.99`: **9.8%** · `<6.5`: **13.7%** | Add `+3% to +5%` penalty if trailer/leaks indicate CGI/production issues, niche fetish/ecchi filters, or polarizing Ep 1 pacing. |
| **`M_disc`** *(Discussion Mult)* | **Tier S:** `1.65×` · **Tier A:** `1.30×` · **Tier B:** `1.00×` · **Tier C:** `0.60×` | Assign from **Model 2 Rubric** (plot hooks, original vs. adaptation, mystery/drama vs. generic isekai). |
| **`k_D`** *(Discussion yield)* | **W12/earlier finale:** `78.7` pts/post<br>**W13 finale / 2-cour:** **`83.1`** pts/post | Reflects the `2×` (`150/post`) Week 13 finale bonus. |
| **`F̂₁₃`** *(Projected W13 Favs)* | Blend of quality rate & `W0_Fav`:<br>`8.5+`: `2.25%` of `Ŵ₁₃` · `8.0–8.5`: `1.04%` · `7.5–8.0`: `0.80%` · `7.0–7.5`: `0.70%` · `6.5–7.0`: `0.55%` · `<6.5`: `0.37%` | Cross-check against pre-season `W0_Fav` growth (`Seq: ~2.16×`, `Non-Seq: ~3.27×` for `W0_Fav ≥ 50`). Use the quality-rate model as primary to avoid overvaluing legacy sequel `W0_Fav`. |

### B. Out-of-Sample Ablation Proof (`10` Modern Full-W13 Seasons, 2024–2026)

What actually separates a winning FAL draft from an average PTW-chasing draft—especially once **Restricted Pool caps** force players out of the obvious Top 3–4 shows and into the **Unrestricted Sleeper Pool** (*Bocchi the Rock*, *Tempal*, *Ikoku Nikki*, *Nippon Sangoku*)? Testing incremental model layers across 10 consecutive full-13-week seasons (`Winter 2024 – Summer 2026`):

#### 1. Unconstrained Top-5 Active vs. Realistic Restricted 8-Show Team (`Max 2 of Top-4 W0 PTW`)

| Drafting Model Layer | Unconstrained Top-5 (`%` / Hits) | **Restricted 8-Show (`%` / Hits)** | **Restricted 8-Show Gap** | **Top-15 Rank `ρ`** |
| :--- | :---: | :---: | ---: | :---: |
| **0. Naive `W0 PTW`** | 83.3% (`2.80/5`) | **76.4%** (`3.20/8`) | −1,022,741 pts | +0.462 |
| **1. Audience Conv. Alone** *(Seq/Non-Seq + `Vel_2w`)* | 81.4% (`2.60/5`) | 81.3% (`3.50/8`) | −803,820 pts | +0.516 |
| **2. + Coarse Score & Drop Tier (`±0.50`)** | **94.5%** (`3.40/5`) | **94.3%** (`5.60/8`) | **−255,001 pts** | **+0.671** |
| **3. + Coarse Discussion Tier (`0.65× / 1.0× / 1.55×`)** | **94.8%** (`3.30/5`) | 93.6% (`5.40/8`) | −280,049 pts | +0.671 |
| **4. Oracle Watching + Coarse Score/Drop + Disc** | **99.3%** (`4.40/5`) | **98.8%** (`6.80/8`) | **−47,339 pts** | **+0.873** |

*(Under a stricter **`Max 1 of Top-3 W0 PTW`** cap, results mirror the same curve: Naive PTW `77.9%` / `3.60/8` → Layer 2 **`92.8%`** / **`5.40/8`** → Layer 4 **`98.7%`** / **`6.80/8`**.)*

#### 2. Pure Unrestricted Sleeper Pool (`Top-5 OUTSIDE Top-4 W0 PTW` — The *Bocchi* / *Tempal* Zone)

| Drafting Model Layer | % of Oracle Sleepers | Avg Sleeper Hits | Avg Gap vs. Oracle | Sleeper Top-15 `ρ` | Key Lesson |
| :--- | ---: | :---: | ---: | :---: | :--- |
| **0. Naive `W0 PTW` (`#5–#9`)** | **76.1%** | **1.60 / 5** | −584,248 pts | **+0.259** | Outside the Top 4, raw pre-season PTW is barely better than random! |
| **1. Audience Conv. Alone** | 78.5% | 1.90 / 5 | −527,939 pts | +0.298 | Velocity alone helps slightly, but still drafts `<7.0` drop traps. |
| **2. + Coarse Score & Drop (`±0.50`)** | **91.4%** | **3.10 / 5** | **−210,937 pts** | **+0.617** | **Nearly doubles sleeper hit rate (`1.60 → 3.10/5`)** and cuts gap by `+373k`! |
| **3. + Coarse Disc (`0.65×/1.0×/1.55×`)** | 91.0% | 3.10 / 5 | −222,356 pts | **+0.625** | **Important nuance:** Don't let `M_disc` override noisy pre-season `Ŵ₁₃` (avoids over-boosting `20k` cult shows past `60k+` breakouts); use Discussion as a **tiebreaker within volume tiers** and for Ace-week planning. |
| **4. Oracle W + Coarse Score + Disc** | **98.4%** | **4.10 / 5** | **−36,430 pts** | **+0.878** | The final **`+1.0` sleeper hit (`~175k` pts)** comes from **qualitative studio/director/PV scouting** to catch viral `3×–5×` breakouts that pre-season PTW hasn't priced in yet. |

---

## 7. Championship Roster Construction & Automated Scouting Workflow

Use this repeatable **6-Step Checklist** for every new FAL season (both human drafting and daily Gemini Scheduled Actions):

1. **Normalize Everything Against the Current Season's Ace Cap:**
   - Compute `W0_PTW / Ace_Cap` for every eligible show and map its **Ace Cap Window** (Section 2D). Identify 1–2 safe **W1–W3 Aces** (`0.55×–0.90×` Non-Sequels or `≥0.80×` Sequels) and 2–3 **Mid/Late-Season Aces** (`<0.55×` high-Score / high-Disc sleepers that won't cap early).
2. **Screen for Breakouts AND Traps Simultaneously (Never Velocity Alone):**
   - Flag every Non-Sequel with `14-day PTW Velocity ≥ +35%` (breakout pool), then immediately run a **Quality/Drop Audit** (studio, director, trailer, source manga/LN score). Keep the `7.5+` breakouts; ruthlessly fade `<7.0` drop traps unless planning a strict W1–W2 rental.
   - Audit every high-PTW Sequel for **Sequel Fatigue** (multi-year gap, declining prior-cour score, studio downgrade) and downgrade conversion to `0.50×–0.70×` if red flags appear.
3. **Score Every Contender's Discussion Multiplier (`M_disc`) Qualitatively:**
   - Apply the **Model 2 Rubric** (`0.60×` generic isekai dead zone vs. `1.30×–1.80×` unspoiled original / prestige drama / mystery / shipping engine). Check whether discourse is **sustained plot intrigue** (draft!) or **production meltdown / Ep-1 gimmick** (fade or W2-only rental!). Use `M_disc` as a **tiebreaker within volume tiers**, not to override a massive Watching gap.
4. **Check Episode Counts & Finale Timing Early:**
   - Research leaks (e.g. official listings, *SugoiLITE*) for all top contenders with `episodes = TBA`. Upgrade **W13 Finales** (`12 eps W2 prem` or `13 eps W1 prem`) and **2-Cour** shows (`6.73–7.03 Pts/W`); downgrade **10–11 episode early finales** (`4.53 Pts/W`).
5. **Optimize Active 5 vs. Bench 3 for Seasonality:**
   - **All 5 Active slots in Week 1 should be Week 1 premieres** whenever possible. Stash Week 2 (especially in **Winter**) and Week 3+ (especially in **Spring**) anchors on **Bench 3** and execute planned early swaps as they debut.
6. **Budget Your 4 (+1 Wildcard) Swaps Around Week 13:**
   - Spend at most 2–3 swaps in Weeks 1–9 (moving W2/W3 bench anchors Active and ditching any unexpected `<7.0` drop bomb before Week 4/8).
   - **Reserve 1–2 swaps for Weeks 10–13** to load your Week 13 Active 5 with **`≥ 8.0–8.3+` Score + W13 Finale / 2-Cour + Low-Drop** powerhouses (`~121k–158k` W13 EV vs. `~20k` for a sub-7.0 show).

---

## 8. Anti-Bias & Audit Guardrails (Preventing Scouting False Positives & Negatives)

Empirical post-mortems across modern `50k–55k`-cap seasons (Spring 2026 – Winter 2027) exposed **seven recurring analytical failure modes**. Audit every pre-season draft and rotation plan against these guardrails before locking a roster:

1. **Never Over-Index on Prestige MAL Rating When Audience Volume Stalls (The *Medalist* / Non-Romance SoL Trap):**
   - High-scoring (`8.1–8.4+`) non-romance dramas and adult Slice-of-Life shows—especially when gated on **Netflix, Disney+, or Prime**—reliably top out at **`25k–35k` Watching** (*Medalist* `28.2k` / `352k` pts, *City* `31.6k` / `354k` pts, *Ruri no Houseki* `29.4k` / `320k` pts, *Akane-banashi* `35.5k` / `420k` pts). Every `60k+` SoL breakout in our 17-season database (*Skip to Loafer*, *Kaoru Hana*, *Yubisaki*, *Insomnia*, *Koori*, *Kowloon*) had a **Romance hook**.
   - Conversely, a mid-7s high-growth/high-discussion carry (*Mizu Zokusei* `7.11` = `447k`, *Cheat Fuyo* `7.35` beating `7.73` *Doumo* by `+22.4k` through W11) routinely outperforms low-volume prestige picks as a long-term Active Core. Treat low-volume prestige shows as **short-term Score-week (W3/W7/W10) or Bench Aces**, not 13-week Active Cores, unless pre-season PTW breaks out past `25k–30k+`.
2. **Don't Auto-Fade Non-Crunchyroll Historical / Strategy Seinen Epics or Late-Announcement Staff Pedigree Sleepers (False Negative Guard):**
   - Unlike quiet adult SoL, **high-stakes historical / political / war seinen epics** CAN overcome Netflix or Amazon Prime exclusivity when the writing, director, and hook deliver—*Chi. / Orb* (`Fall 2024`, Netflix, 2-ep drop, `54.0k` W, `8.31`, `20.8` DPK → **`492,100` pts**) and *Nippon Sangoku* (`Spring 2026`, Prime Video exclusive, `55.6k` W, `8.58`, `16.9` DPK → **`465,401` pts, `#5` overall**).
   - **Late-Announcement Blindspot:** Shows announced only `6–10` weeks before airing (like *Nippon Sangoku*, announced Jan 27 for an April 5 debut) start with artificially tiny raw PTW (`~8k–15k`). Always screen low-PTW non-sequels for **hidden A-tier staff pedigree** (e.g., *Vinland Saga* CD `Takahiko Abiru` + `Kevin Penkin` + `Studio Kafka` on *Nippon Sangoku*) and late-breaking `Vel_2w` spikes—that is where `#7/#8` championship Bench darts live.
3. **Audit Sequel Efficiency (`Posts/1kW`, S1 Drop %, and S2 `Fav/PTW`)—Never Trust Raw S1 Total Alone:**
   - Before drafting any sequel, verify **all three** of its engagement health signals:
     1. **S1 Discussion per 1,000 Watchers (`DPK`):** Compare against same-season peers, not raw totals.
     2. **S1 Drop Rate (`Drop / W+C`):** A `5%+` S1 drop rate (e.g., premise bait-and-switch or weak reception) predicts sharp S2 attrition.
     3. **S2 Pre-Season `Fav/PTW`:** Bottom-quartile `Fav/PTW` (`≤ 0.12%` among top-15 PTW) signals passive list-clicking rather than active fans.
   - *Case study:* *Marriagetoxin* S1 (`7.51`, `5.7%` drop, `12.8` posts/1kW, `#8` in Spring 2026 at `385k`) and S2 (`0.11%` Fav/PTW—2nd lowest in the top 15) is a textbook fade once raw totals are normalized.
4. **Sanity-Check Source Data for Cumulative-vs-Weekly Column Artifacts:**
   - Whenever a single week's `discussion` equals `all_discussion` (or exceeds `~350` posts in Week 13 while a prior week is missing), verify the raw weekly delta (`all_discussion[W] − all_discussion[W_prev]`) before citing totals or calibrating `M_disc`. *(Fixed across 66 rows in `data/spring_2026/fal_weekly.csv` and guarded in `scripts/import_retrospective_sheets.py`.)*
5. **Never Trust Single-Point Deterministic DP (`σ = 0`) — Stress-Test Against `Koori` + `Ao no Hako` Gatekeeper Lockouts:**
   - Deterministic DP assumes every `58k–64k` show cleanly caps on schedule, making fragile 4-swap **Booster (`+10,000`)** scripts look artificially optimal.
   - In real `50k–55k` seasons, two strong shows often hover at **`48k–54k` uncapped for 8+ straight weeks** (e.g., *Koori S2* & *Ao no Hako S2* in Fall 2026), blocking every mid-tier Active Ace and invalidating weak `~34k` W13 Auto-Ace bench pieces.
   - **Anti-Gatekeeper Rules:**
     - **Stash your highest-score `48k–64k` gatekeeper risk on Bench in W1–W5** so early Aces clear before it enters Active.
     - **Draft category specialists** (Discussion engines for W2/W4/W6/W8; pre-season Favorites anchors for W5/W9/W12) that can outscore a `50k` gatekeeper on non-Score weeks without burning 2 swaps.
     - **Treat Extra Swap (`−5,000`) as a first-class plan (`~45%–85%` optimal across messy scenarios)**—never sacrifice a `+75,000` Ace just to protect a `+10,000` Booster.
6. **Do Not Park `Week 3+` Premieres Active in W1–W2 Just to Save a Swap:**
   - Eating `0` points for two straight weeks bleeds `24k–37k` pts vs. an early W1 carry. Stash `W3+` heavyweights (e.g., *Sakamoto Days*) on **Bench 3** and swap them in on W3/W4 right before their Ace window.
7. **Verify Live Official Eligibility, Removals, and Pre-Lock Multi-Episode Drops:**
   - Never rely solely on Jikan `type` (`TV` vs. `ONA`) or static rules. Always cross-check the live `fal.myanimelist.net/<season>` registration pool for **officially eligible ONAs**, **blacklisted titles**, and **late removals** (e.g., pre-lock multi-episode drops removed before registration closes), and record all overrides in `data/<season>/fal_official_overrides.json`.



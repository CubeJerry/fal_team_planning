# Spring 2024 FAL — Retrospective Season Summary

## Snapshot Overview
- **Season Folder:** `data/spring_2024/` (`retrospective_sheet` | status: `ended`)
- **Source Archive:** [Shared FAL Spreadsheet](https://docs.google.com/spreadsheets/d/1zWmGswnjLzFlLQhnihjg1LFloayqJOr1WG6gv2WvFUE) | Participants: `27,278` | Ace Cap: **`70,000`**
- **Latest Snapshot (UTC):** `2024-06-30T22:01:00Z`
- **Longitudinal History Preserved:** `18` total snapshots across `18` UTC day(s) (`2024-03-03T23:01:00Z` → `2024-06-30T22:01:00Z`, span `118.96` days / `2855.0` hours)
- **Tracked Spring 2024 Entries:** `55` total (`38` eligible, `0` borderline/verify, `5` blacklisted, `12` other ineligible)
- **Season Window (UTC):** `2024-03-31T22:00:00Z` → `2024-06-30T22:00:00Z` | Ace Cap = **`70,000`** Watching+Completed.
- **Full Longitudinal Datasets:** [`shows.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/spring_2024/shows.csv) (metadata) | [`history.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/spring_2024/history.csv) (slim append-only snapshots) | [`daily_growth.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/spring_2024/daily_growth.csv) (daily time-series) | [`fal_weekly.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/spring_2024/fal_weekly.csv) (weekly FAL points & discussion). Query arbitrary dates via `python scripts/query_history.py --season spring_2024 --days-ago 5`.

## 1. Leaderboard — FAL Eligible Shows (Ranked by Watching + Completed)

| # | Title (MAL ID) | Watching (W+C) | PTW | Dropped | Favs | Score | Seq? | Eps | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| 1 | [Kaijuu 8-gou](https://myanimelist.net/anime/52588) (`52588`) | 229,256 | 99,698 | 2,261 | 2,943 | 8.38 | No | 12 | Week 2 |
| 2 | [Wind Breaker](https://myanimelist.net/anime/54900) (`54900`) | 153,932 | 59,460 | 5,803 | 1,579 | 7.85 | No | 13 | Week 1 |
| 3 | [Tensei shitara Dainana Ouji Datta node, Kimama ni Majutsu wo Kiwamemasu](https://myanimelist.net/anime/53516) (`53516`) | 98,848 | 29,425 | 4,191 | 738 | 7.51 | No | 12 | Week 1 |
| 4 | [Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life](https://myanimelist.net/anime/56923) (`56923`) | 90,958 | 29,741 | 4,255 | 561 | 6.85 | No | 12 | Week 2 |
| 5 | [Ookami to Koushinryou: Merchant Meets the Wise Wolf](https://myanimelist.net/anime/51122) (`51122`) | 90,659 | 71,356 | 4,055 | 952 | 8.09 | No | 25 | Week 1 |
| 6 | [Maou no Ore ga Dorei Elf wo Yome ni Shitanda ga, Dou Medereba Ii?](https://myanimelist.net/anime/53434) (`53434`) | 84,368 | 31,450 | 2,912 | 526 | 7.34 | No | 12 | Week 1 |
| 7 | [Re:Monster](https://myanimelist.net/anime/56690) (`56690`) | 81,136 | 19,429 | 7,417 | 355 | 6.59 | No | 12 | Week 1 |
| 8 | [Tensei Kizoku, Kantei Skill de Nariagaru](https://myanimelist.net/anime/55265) (`55265`) | 66,565 | 22,159 | 2,922 | 245 | 7.16 | No | 12 | Week 1 |
| 9 | [Sentai Daishikkaku](https://myanimelist.net/anime/53770) (`53770`) | 61,832 | 48,911 | 3,003 | 583 | 7.46 | No | 12 | Week 1 |
| 10 | [Jiisan Baasan Wakagaeru](https://myanimelist.net/anime/56230) (`56230`) | 51,191 | 40,353 | 7,544 | 427 | 7.49 | No | 11 | Week 1 |
| 11 | [Yoru no Kurage wa Oyogenai](https://myanimelist.net/anime/54839) (`54839`) | 50,973 | 36,402 | 2,145 | 708 | 7.91 | No | 12 | Week 1 |
| 12 | [Unnamed Memory](https://myanimelist.net/anime/53835) (`53835`) | 50,928 | 38,511 | 7,068 | 404 | 6.65 | No | 12 | Week 2 |
| 13 | [Mahouka Koukou no Rettousei 3rd Season](https://myanimelist.net/anime/50713) (`50713`) | 50,216 | 52,239 | 2,085 | 429 | 7.11 | Yes | 13 | Week 1 |
| 14 | [Bartender: Kami no Glass](https://myanimelist.net/anime/53407) (`53407`) | 49,649 | 35,031 | 4,084 | 356 | 7.41 | No | 12 | Week 1 |
| 15 | [Hananoi-kun to Koi no Yamai](https://myanimelist.net/anime/55597) (`55597`) | 44,526 | 35,608 | 7,370 | 402 | 6.72 | No | 12 | Week 1 |
| 16 | [Date A Live V](https://myanimelist.net/anime/52196) (`52196`) | 38,432 | 58,725 | 945 | 1,152 | 7.75 | Yes | 12 | Week 2 |
| 17 | [Maou Gakuin no Futekigousha II: Shijou Saikyou no Maou no Shiso, Tensei shite Shison-tachi no Gakkou e Kayou Part 2](https://myanimelist.net/anime/48418) (`48418`) | 38,215 | 101,462 | 3,114 | 807 | 6.69 | Yes | 12 | Week 2 |
| 18 | [Yozakura-san Chi no Daisakusen](https://myanimelist.net/anime/53865) (`53865`) | 37,745 | 35,435 | 3,894 | 327 | 7.21 | No | 27 | Week 1 |
| 19 | [Kaii to Otome to Kamikakushi](https://myanimelist.net/anime/54199) (`54199`) | 34,768 | 30,122 | 4,241 | 225 | 6.79 | No | 12 | Week 2 |
| 20 | [Yuru Camp△ Season 3](https://myanimelist.net/anime/53410) (`53410`) | 33,810 | 39,224 | 767 | 469 | 8.06 | Yes | 12 | Week 1 |
| 21 | [Kami wa Game ni Ueteiru.](https://myanimelist.net/anime/50869) (`50869`) | 33,501 | 24,503 | 7,613 | 215 | 6.23 | No | 13 | Week 1 |
| 22 | [One Room, Hiatari Futsuu, Tenshi-tsuki.](https://myanimelist.net/anime/56838) (`56838`) | 32,833 | 18,225 | 2,802 | 286 | 7.06 | No | 12 | Week 1 |
| 23 | [Shuumatsu Train Doko e Iku?](https://myanimelist.net/anime/53356) (`53356`) | 32,422 | 19,299 | 2,146 | 198 | 7.46 | No | 12 | Week 1 |
| 24 | [Kenka Dokugaku](https://myanimelist.net/anime/58080) (`58080`) | 32,162 | 15,381 | 2,740 | 223 | 7.33 | No | 12 | Week 2 |
| 25 | [Kuroshitsuji: Kishuku Gakkou-hen](https://myanimelist.net/anime/55855) (`55855`) | 30,065 | 38,019 | 770 | 540 | 7.94 | No | 11 | Week 2 |
| 26 | [Henjin no Salad Bowl](https://myanimelist.net/anime/55877) (`55877`) | 28,364 | 14,510 | 2,402 | 108 | 7.31 | No | 12 | Week 1 |
| 27 | [Sasayaku You ni Koi wo Utau](https://myanimelist.net/anime/54233) (`54233`) | 28,209 | 40,569 | 3,786 | 710 | 7.12 | No | 12 | Week 2 |
| 28 | [Girls Band Cry](https://myanimelist.net/anime/55102) (`55102`) | 28,035 | 26,236 | 1,285 | 953 | 8.49 | No | 13 | Week 1 |
| 29 | [Blue Archive the Animation](https://myanimelist.net/anime/54309) (`54309`) | 26,322 | 21,872 | 3,228 | 974 | 7.14 | No | 12 | Week 1 |
| 30 | [Hibike! Euphonium 3](https://myanimelist.net/anime/39894) (`39894`) | 25,087 | 36,648 | 398 | 686 | 8.73 | Yes | 13 | Week 1 |
| 31 | [Seiyuu Radio no Uraomote](https://myanimelist.net/anime/53912) (`53912`) | 21,806 | 18,901 | 2,122 | 150 | 7.01 | No | 12 | Week 2 |
| 32 | [Shinigami Bocchan to Kuro Maid 3rd Season](https://myanimelist.net/anime/56738) (`56738`) | 20,000 | 20,618 | 415 | 148 | 8.13 | Yes | 12 | Week 1 |
| 33 | [Vampire Dormitory](https://myanimelist.net/anime/57031) (`57031`) | 16,457 | 14,315 | 2,927 | 174 | 6.15 | No | 12 | Week 1 |
| 34 | [Tadaima, Okaeri](https://myanimelist.net/anime/56768) (`56768`) | 15,862 | 12,141 | 1,575 | 260 | 7.82 | No | 12 | Week 2 |
| 35 | [Astro Note](https://myanimelist.net/anime/57391) (`57391`) | 12,246 | 10,177 | 2,565 | 56 | 6.60 | No | 12 | Week 1 |
| 36 | [Karasu wa Aruji wo Erabanai](https://myanimelist.net/anime/56980) (`56980`) | 11,667 | 11,816 | 942 | 95 | 7.56 | No | 20 | Week 1 |
| 37 | [Tonari no Youkai-san](https://myanimelist.net/anime/51461) (`51461`) | 8,563 | 7,521 | 1,401 | 54 | 7.30 | No | 13 | Week 1 |
| 38 | [Highspeed Etoile](https://myanimelist.net/anime/52405) (`52405`) | 4,441 | 8,192 | 2,156 | 85 | 6.11 | No | 12 | Week 1 |

### Explicitly Blacklisted Spring 2024 Shows (Ineligible per FAL Rules)
- **Mushoku Tensei II: Isekai Ittara Honki Dasu Part 2** (`55888`) — Watching: `208,208`, Members: `318,916`, Favs: `2,534`, Aired: `2024-04-07`
- **Kimetsu no Yaiba: Hashira Geiko-hen** (`55701`) — Watching: `203,146`, Members: `376,043`, Favs: `3,179`, Aired: `2024-05-12`
- **Kono Subarashii Sekai ni Shukufuku wo! 3** (`49458`) — Watching: `180,847`, Members: `382,743`, Favs: `4,718`, Aired: `2024-04-10`
- **Tensei shitara Slime Datta Ken 3rd Season** (`53580`) — Watching: `157,376`, Members: `292,582`, Favs: `3,458`, Aired: `2024-04-05`
- **Boku no Hero Academia 7th Season** (`54789`) — Watching: `114,646`, Members: `250,657`, Favs: `1,617`, Aired: `2024-05-04`

## 2. Growth Velocity Tables (Eligible Shows)
_Legend: 🔥 = annualized weekly pace >= 5,000 PTW/wk (breakout trigger); ⭐ = >= 2,000 PTW/wk (watchlist trigger)._

### 24-Hour Growth
_Insufficient history for 24-hour growth (need snapshot >= 12h old; current span: 2855.0h across 18 snapshot(s))._

### 3-Day Growth
_Insufficient history for 3-day growth (need snapshot >= 48h old; current span: 2855.0h across 18 snapshot(s))._

### 7-Day Growth (vs. `2024-06-23T22:00:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Girls Band Cry | 26,236 | +1,759 | +7.19% | +1,759 | No | Week 1 |
| 2 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 71,356 | +1,020 | +1.45% | +1,020 | No | Week 1 |
| 3 | Yozakura-san Chi no Daisakusen | 35,435 | +515 | +1.47% | +515 | No | Week 1 |
| 4 | Shuumatsu Train Doko e Iku? | 19,299 | +510 | +2.71% | +510 | No | Week 1 |
| 5 | Sentai Daishikkaku | 48,911 | +490 | +1.01% | +490 | No | Week 1 |
| 6 | Yoru no Kurage wa Oyogenai | 36,402 | +471 | +1.31% | +471 | No | Week 1 |
| 7 | Karasu wa Aruji wo Erabanai | 11,816 | +470 | +4.14% | +470 | No | Week 1 |
| 8 | Kenka Dokugaku | 15,381 | +293 | +1.94% | +293 | No | Week 2 |
| 9 | Bartender: Kami no Glass | 35,031 | +220 | +0.63% | +220 | No | Week 1 |
| 10 | Jiisan Baasan Wakagaeru | 40,353 | +165 | +0.41% | +165 | No | Week 1 |
| 11 | Henjin no Salad Bowl | 14,510 | +163 | +1.14% | +163 | No | Week 1 |
| 12 | Kaii to Otome to Kamikakushi | 30,122 | +141 | +0.47% | +141 | No | Week 2 |
| 13 | Sasayaku You ni Koi wo Utau | 40,569 | +134 | +0.33% | +134 | No | Week 2 |
| 14 | Tonari no Youkai-san | 7,521 | +96 | +1.29% | +96 | No | Week 1 |
| 15 | Hibike! Euphonium 3 | 36,648 | +86 | +0.24% | +86 | Yes | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Girls Band Cry | 24,477 | 26,236 | +1,759 | +7.19% | No | Week 1 |
| 2 | Karasu wa Aruji wo Erabanai | 11,346 | 11,816 | +470 | +4.14% | No | Week 1 |
| 3 | Shuumatsu Train Doko e Iku? | 18,789 | 19,299 | +510 | +2.71% | No | Week 1 |
| 4 | Kenka Dokugaku | 15,088 | 15,381 | +293 | +1.94% | No | Week 2 |
| 5 | Yozakura-san Chi no Daisakusen | 34,920 | 35,435 | +515 | +1.47% | No | Week 1 |
| 6 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 70,336 | 71,356 | +1,020 | +1.45% | No | Week 1 |
| 7 | Yoru no Kurage wa Oyogenai | 35,931 | 36,402 | +471 | +1.31% | No | Week 1 |
| 8 | Tonari no Youkai-san | 7,425 | 7,521 | +96 | +1.29% | No | Week 1 |
| 9 | Henjin no Salad Bowl | 14,347 | 14,510 | +163 | +1.14% | No | Week 1 |
| 10 | Sentai Daishikkaku | 48,421 | 48,911 | +490 | +1.01% | No | Week 1 |
| 11 | Bartender: Kami no Glass | 34,811 | 35,031 | +220 | +0.63% | No | Week 1 |
| 12 | Kaii to Otome to Kamikakushi | 29,981 | 30,122 | +141 | +0.47% | No | Week 2 |
| 13 | Astro Note | 10,130 | 10,177 | +47 | +0.46% | No | Week 1 |
| 14 | Jiisan Baasan Wakagaeru | 40,188 | 40,353 | +165 | +0.41% | No | Week 1 |
| 15 | One Room, Hiatari Futsuu, Tenshi-tsuki. | 18,155 | 18,225 | +70 | +0.39% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Kaijuu 8-gou | 2,943 | +452 | +18.15% | 99,698 | No | Week 2 |
| 2 | Hibike! Euphonium 3 | 686 | +260 | +61.03% | 36,648 | Yes | Week 1 |
| 3 | Girls Band Cry | 953 | +244 | +34.41% | 26,236 | No | Week 1 |
| 4 | Wind Breaker | 1,579 | +195 | +14.09% | 59,460 | No | Week 1 |
| 5 | Date A Live V | 1,152 | +87 | +8.17% | 58,725 | Yes | Week 2 |
| 6 | Yoru no Kurage wa Oyogenai | 708 | +57 | +8.76% | 36,402 | No | Week 1 |
| 7 | Unnamed Memory | 404 | +56 | +16.09% | 38,511 | No | Week 2 |
| 8 | Tensei shitara Dainana Ouji Datta node, Kimama ni Majutsu wo Kiwamemasu | 738 | +47 | +6.80% | 29,425 | No | Week 1 |
| 9 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 561 | +45 | +8.72% | 29,741 | No | Week 2 |
| 10 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 952 | +39 | +4.27% | 71,356 | No | Week 1 |
| 11 | Tensei Kizoku, Kantei Skill de Nariagaru | 245 | +34 | +16.11% | 22,159 | No | Week 1 |
| 12 | Shuumatsu Train Doko e Iku? | 198 | +34 | +20.73% | 19,299 | No | Week 1 |
| 13 | Sentai Daishikkaku | 583 | +31 | +5.62% | 48,911 | No | Week 1 |
| 14 | Blue Archive the Animation | 974 | +29 | +3.07% | 21,872 | No | Week 1 |
| 15 | Tadaima, Okaeri | 260 | +26 | +11.11% | 12,141 | No | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Hibike! Euphonium 3 | 426 | 686 | +260 | +61.03% | Yes | Week 1 |
| 2 | Girls Band Cry | 709 | 953 | +244 | +34.41% | No | Week 1 |
| 3 | Shuumatsu Train Doko e Iku? | 164 | 198 | +34 | +20.73% | No | Week 1 |
| 4 | Karasu wa Aruji wo Erabanai | 79 | 95 | +16 | +20.25% | No | Week 1 |
| 5 | Kaijuu 8-gou | 2,491 | 2,943 | +452 | +18.15% | No | Week 2 |
| 6 | Shinigami Bocchan to Kuro Maid 3rd Season | 126 | 148 | +22 | +17.46% | Yes | Week 1 |
| 7 | Tensei Kizoku, Kantei Skill de Nariagaru | 211 | 245 | +34 | +16.11% | No | Week 1 |
| 8 | Unnamed Memory | 348 | 404 | +56 | +16.09% | No | Week 2 |
| 9 | Tonari no Youkai-san | 47 | 54 | +7 | +14.89% | No | Week 1 |
| 10 | Wind Breaker | 1,384 | 1,579 | +195 | +14.09% | No | Week 1 |
| 11 | Tadaima, Okaeri | 234 | 260 | +26 | +11.11% | No | Week 2 |
| 12 | Astro Note | 51 | 56 | +5 | +9.80% | No | Week 1 |
| 13 | Yoru no Kurage wa Oyogenai | 651 | 708 | +57 | +8.76% | No | Week 1 |
| 14 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 516 | 561 | +45 | +8.72% | No | Week 2 |
| 15 | Date A Live V | 1,065 | 1,152 | +87 | +8.17% | Yes | Week 2 |

### 14-Day Growth (vs. `2024-06-16T22:01:00Z`, Δ `336.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Girls Band Cry | 26,236 | +3,414 | +14.96% | +1,707 | No | Week 1 |
| 2 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 71,356 | +2,000 | +2.88% | +1,000 | No | Week 1 |
| 3 | Yoru no Kurage wa Oyogenai | 36,402 | +1,576 | +4.53% | +788 | No | Week 1 |
| 4 | Sentai Daishikkaku | 48,911 | +1,328 | +2.79% | +664 | No | Week 1 |
| 5 | Shuumatsu Train Doko e Iku? | 19,299 | +1,066 | +5.85% | +533 | No | Week 1 |
| 6 | Yozakura-san Chi no Daisakusen | 35,435 | +1,053 | +3.06% | +526 | No | Week 1 |
| 7 | Wind Breaker | 59,460 | +880 | +1.50% | +440 | No | Week 1 |
| 8 | Karasu wa Aruji wo Erabanai | 11,816 | +831 | +7.56% | +416 | No | Week 1 |
| 9 | Kaii to Otome to Kamikakushi | 30,122 | +710 | +2.41% | +355 | No | Week 2 |
| 10 | Kenka Dokugaku | 15,381 | +703 | +4.79% | +352 | No | Week 2 |
| 11 | Blue Archive the Animation | 21,872 | +533 | +2.50% | +266 | No | Week 1 |
| 12 | Bartender: Kami no Glass | 35,031 | +455 | +1.32% | +228 | No | Week 1 |
| 13 | Henjin no Salad Bowl | 14,510 | +393 | +2.78% | +196 | No | Week 1 |
| 14 | Jiisan Baasan Wakagaeru | 40,353 | +350 | +0.87% | +175 | No | Week 1 |
| 15 | Sasayaku You ni Koi wo Utau | 40,569 | +346 | +0.86% | +173 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Girls Band Cry | 22,822 | 26,236 | +3,414 | +14.96% | No | Week 1 |
| 2 | Karasu wa Aruji wo Erabanai | 10,985 | 11,816 | +831 | +7.56% | No | Week 1 |
| 3 | Shuumatsu Train Doko e Iku? | 18,233 | 19,299 | +1,066 | +5.85% | No | Week 1 |
| 4 | Kenka Dokugaku | 14,678 | 15,381 | +703 | +4.79% | No | Week 2 |
| 5 | Yoru no Kurage wa Oyogenai | 34,826 | 36,402 | +1,576 | +4.53% | No | Week 1 |
| 6 | Tonari no Youkai-san | 7,297 | 7,521 | +224 | +3.07% | No | Week 1 |
| 7 | Yozakura-san Chi no Daisakusen | 34,382 | 35,435 | +1,053 | +3.06% | No | Week 1 |
| 8 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 69,356 | 71,356 | +2,000 | +2.88% | No | Week 1 |
| 9 | Sentai Daishikkaku | 47,583 | 48,911 | +1,328 | +2.79% | No | Week 1 |
| 10 | Henjin no Salad Bowl | 14,117 | 14,510 | +393 | +2.78% | No | Week 1 |
| 11 | Blue Archive the Animation | 21,339 | 21,872 | +533 | +2.50% | No | Week 1 |
| 12 | Kaii to Otome to Kamikakushi | 29,412 | 30,122 | +710 | +2.41% | No | Week 2 |
| 13 | Wind Breaker | 58,580 | 59,460 | +880 | +1.50% | No | Week 1 |
| 14 | Bartender: Kami no Glass | 34,576 | 35,031 | +455 | +1.32% | No | Week 1 |
| 15 | Astro Note | 10,072 | 10,177 | +105 | +1.04% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Kaijuu 8-gou | 2,943 | +707 | +31.62% | 99,698 | No | Week 2 |
| 2 | Girls Band Cry | 953 | +355 | +59.36% | 26,236 | No | Week 1 |
| 3 | Hibike! Euphonium 3 | 686 | +308 | +81.48% | 36,648 | Yes | Week 1 |
| 4 | Wind Breaker | 1,579 | +278 | +21.37% | 59,460 | No | Week 1 |
| 5 | Yoru no Kurage wa Oyogenai | 708 | +157 | +28.49% | 36,402 | No | Week 1 |
| 6 | Tensei shitara Dainana Ouji Datta node, Kimama ni Majutsu wo Kiwamemasu | 738 | +137 | +22.80% | 29,425 | No | Week 1 |
| 7 | Date A Live V | 1,152 | +105 | +10.03% | 58,725 | Yes | Week 2 |
| 8 | Unnamed Memory | 404 | +73 | +22.05% | 38,511 | No | Week 2 |
| 9 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 952 | +72 | +8.18% | 71,356 | No | Week 1 |
| 10 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 561 | +65 | +13.10% | 29,741 | No | Week 2 |
| 11 | Bartender: Kami no Glass | 356 | +61 | +20.68% | 35,031 | No | Week 1 |
| 12 | Jiisan Baasan Wakagaeru | 427 | +59 | +16.03% | 40,353 | No | Week 1 |
| 13 | Maou no Ore ga Dorei Elf wo Yome ni Shitanda ga, Dou Medereba Ii? | 526 | +54 | +11.44% | 31,450 | No | Week 1 |
| 14 | Re:Monster | 355 | +53 | +17.55% | 19,429 | No | Week 1 |
| 15 | Tensei Kizoku, Kantei Skill de Nariagaru | 245 | +50 | +25.64% | 22,159 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Hibike! Euphonium 3 | 378 | 686 | +308 | +81.48% | Yes | Week 1 |
| 2 | Girls Band Cry | 598 | 953 | +355 | +59.36% | No | Week 1 |
| 3 | Shinigami Bocchan to Kuro Maid 3rd Season | 104 | 148 | +44 | +42.31% | Yes | Week 1 |
| 4 | Henjin no Salad Bowl | 81 | 108 | +27 | +33.33% | No | Week 1 |
| 5 | Astro Note | 42 | 56 | +14 | +33.33% | No | Week 1 |
| 6 | Kaijuu 8-gou | 2,236 | 2,943 | +707 | +31.62% | No | Week 2 |
| 7 | Shuumatsu Train Doko e Iku? | 153 | 198 | +45 | +29.41% | No | Week 1 |
| 8 | Yoru no Kurage wa Oyogenai | 551 | 708 | +157 | +28.49% | No | Week 1 |
| 9 | Tensei Kizoku, Kantei Skill de Nariagaru | 195 | 245 | +50 | +25.64% | No | Week 1 |
| 10 | Tensei shitara Dainana Ouji Datta node, Kimama ni Majutsu wo Kiwamemasu | 601 | 738 | +137 | +22.80% | No | Week 1 |
| 11 | Unnamed Memory | 331 | 404 | +73 | +22.05% | No | Week 2 |
| 12 | Karasu wa Aruji wo Erabanai | 78 | 95 | +17 | +21.79% | No | Week 1 |
| 13 | Wind Breaker | 1,301 | 1,579 | +278 | +21.37% | No | Week 1 |
| 14 | Bartender: Kami no Glass | 295 | 356 | +61 | +20.68% | No | Week 1 |
| 15 | Re:Monster | 302 | 355 | +53 | +17.55% | No | Week 1 |

### Cumulative Growth Since First Snapshot (119.0 days) (vs. `2024-03-03T23:01:00Z`, Δ `2855.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Wind Breaker ⭐ | 59,460 | +37,073 | +165.60% | +2,182 | No | Week 1 |
| 2 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 71,356 | +27,991 | +64.55% | +1,647 | No | Week 1 |
| 3 | Jiisan Baasan Wakagaeru | 40,353 | +24,735 | +158.37% | +1,456 | No | Week 1 |
| 4 | Yoru no Kurage wa Oyogenai | 36,402 | +24,705 | +211.21% | +1,454 | No | Week 1 |
| 5 | Kaijuu 8-gou | 99,698 | +21,090 | +26.83% | +1,241 | No | Week 2 |
| 6 | Girls Band Cry | 26,236 | +19,073 | +266.27% | +1,122 | No | Week 1 |
| 7 | Kaii to Otome to Kamikakushi | 30,122 | +18,937 | +169.31% | +1,114 | No | Week 2 |
| 8 | Sentai Daishikkaku | 48,911 | +18,866 | +62.79% | +1,110 | No | Week 1 |
| 9 | Bartender: Kami no Glass | 35,031 | +15,190 | +76.56% | +894 | No | Week 1 |
| 10 | Unnamed Memory | 38,511 | +14,887 | +63.02% | +876 | No | Week 2 |
| 11 | Maou no Ore ga Dorei Elf wo Yome ni Shitanda ga, Dou Medereba Ii? | 31,450 | +14,722 | +88.01% | +866 | No | Week 1 |
| 12 | Shuumatsu Train Doko e Iku? | 19,299 | +14,648 | +314.94% | +862 | No | Week 1 |
| 13 | Yozakura-san Chi no Daisakusen | 35,435 | +14,404 | +68.49% | +848 | No | Week 1 |
| 14 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 29,741 | +13,509 | +83.22% | +795 | No | Week 2 |
| 15 | Kenka Dokugaku | 15,381 | +11,708 | +318.76% | +689 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Kenka Dokugaku | 3,673 | 15,381 | +11,708 | +318.76% | No | Week 2 |
| 2 | Shuumatsu Train Doko e Iku? | 4,651 | 19,299 | +14,648 | +314.94% | No | Week 1 |
| 3 | Girls Band Cry | 7,163 | 26,236 | +19,073 | +266.27% | No | Week 1 |
| 4 | Yoru no Kurage wa Oyogenai | 11,697 | 36,402 | +24,705 | +211.21% | No | Week 1 |
| 5 | Karasu wa Aruji wo Erabanai | 4,245 | 11,816 | +7,571 | +178.35% | No | Week 1 |
| 6 | Henjin no Salad Bowl | 5,348 | 14,510 | +9,162 | +171.32% | No | Week 1 |
| 7 | Kaii to Otome to Kamikakushi | 11,185 | 30,122 | +18,937 | +169.31% | No | Week 2 |
| 8 | Wind Breaker | 22,387 | 59,460 | +37,073 | +165.60% | No | Week 1 |
| 9 | Jiisan Baasan Wakagaeru | 15,618 | 40,353 | +24,735 | +158.37% | No | Week 1 |
| 10 | Tonari no Youkai-san | 3,310 | 7,521 | +4,211 | +127.22% | No | Week 1 |
| 11 | Re:Monster | 9,085 | 19,429 | +10,344 | +113.86% | No | Week 1 |
| 12 | Maou no Ore ga Dorei Elf wo Yome ni Shitanda ga, Dou Medereba Ii? | 16,728 | 31,450 | +14,722 | +88.01% | No | Week 1 |
| 13 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 16,232 | 29,741 | +13,509 | +83.22% | No | Week 2 |
| 14 | Astro Note | 5,575 | 10,177 | +4,602 | +82.55% | No | Week 1 |
| 15 | Tadaima, Okaeri | 6,784 | 12,141 | +5,357 | +78.97% | No | Week 2 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Kaijuu 8-gou | 2,943 | +2,417 | +459.51% | 99,698 | No | Week 2 |
| 2 | Wind Breaker | 1,579 | +1,465 | +1285.09% | 59,460 | No | Week 1 |
| 3 | Girls Band Cry | 953 | +919 | +2702.94% | 26,236 | No | Week 1 |
| 4 | Blue Archive the Animation | 974 | +782 | +407.29% | 21,872 | No | Week 1 |
| 5 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 952 | +720 | +310.34% | 71,356 | No | Week 1 |
| 6 | Yoru no Kurage wa Oyogenai | 708 | +686 | +3118.18% | 36,402 | No | Week 1 |
| 7 | Hibike! Euphonium 3 | 686 | +558 | +435.94% | 36,648 | Yes | Week 1 |
| 8 | Tensei shitara Dainana Ouji Datta node, Kimama ni Majutsu wo Kiwamemasu | 738 | +537 | +267.16% | 29,425 | No | Week 1 |
| 9 | Date A Live V | 1,152 | +518 | +81.70% | 58,725 | Yes | Week 2 |
| 10 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 561 | +460 | +455.45% | 29,741 | No | Week 2 |
| 11 | Maou no Ore ga Dorei Elf wo Yome ni Shitanda ga, Dou Medereba Ii? | 526 | +452 | +610.81% | 31,450 | No | Week 1 |
| 12 | Sasayaku You ni Koi wo Utau | 710 | +395 | +125.40% | 40,569 | No | Week 2 |
| 13 | Sentai Daishikkaku | 583 | +368 | +171.16% | 48,911 | No | Week 1 |
| 14 | Jiisan Baasan Wakagaeru | 427 | +365 | +588.71% | 40,353 | No | Week 1 |
| 15 | Kuroshitsuji: Kishuku Gakkou-hen | 540 | +339 | +168.66% | 38,019 | No | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Yoru no Kurage wa Oyogenai | 22 | 708 | +686 | +3118.18% | No | Week 1 |
| 2 | Girls Band Cry | 34 | 953 | +919 | +2702.94% | No | Week 1 |
| 3 | Wind Breaker | 114 | 1,579 | +1,465 | +1285.09% | No | Week 1 |
| 4 | Kenka Dokugaku | 25 | 223 | +198 | +792.00% | No | Week 2 |
| 5 | Re:Monster | 42 | 355 | +313 | +745.24% | No | Week 1 |
| 6 | Kaii to Otome to Kamikakushi | 27 | 225 | +198 | +733.33% | No | Week 2 |
| 7 | Tadaima, Okaeri | 36 | 260 | +224 | +622.22% | No | Week 2 |
| 8 | Maou no Ore ga Dorei Elf wo Yome ni Shitanda ga, Dou Medereba Ii? | 74 | 526 | +452 | +610.81% | No | Week 1 |
| 9 | Jiisan Baasan Wakagaeru | 62 | 427 | +365 | +588.71% | No | Week 1 |
| 10 | Bartender: Kami no Glass | 59 | 356 | +297 | +503.39% | No | Week 1 |
| 11 | Tensei Kizoku, Kantei Skill de Nariagaru | 42 | 245 | +203 | +483.33% | No | Week 1 |
| 12 | Kaijuu 8-gou | 526 | 2,943 | +2,417 | +459.51% | No | Week 2 |
| 13 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 101 | 561 | +460 | +455.45% | No | Week 2 |
| 14 | Hibike! Euphonium 3 | 128 | 686 | +558 | +435.94% | Yes | Week 1 |
| 15 | Blue Archive the Animation | 192 | 974 | +782 | +407.29% | No | Week 1 |

### Since Prior Snapshot (168.0h) (vs. `2024-06-23T22:00:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Girls Band Cry | 26,236 | +1,759 | +7.19% | +1,759 | No | Week 1 |
| 2 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 71,356 | +1,020 | +1.45% | +1,020 | No | Week 1 |
| 3 | Yozakura-san Chi no Daisakusen | 35,435 | +515 | +1.47% | +515 | No | Week 1 |
| 4 | Shuumatsu Train Doko e Iku? | 19,299 | +510 | +2.71% | +510 | No | Week 1 |
| 5 | Sentai Daishikkaku | 48,911 | +490 | +1.01% | +490 | No | Week 1 |
| 6 | Yoru no Kurage wa Oyogenai | 36,402 | +471 | +1.31% | +471 | No | Week 1 |
| 7 | Karasu wa Aruji wo Erabanai | 11,816 | +470 | +4.14% | +470 | No | Week 1 |
| 8 | Kenka Dokugaku | 15,381 | +293 | +1.94% | +293 | No | Week 2 |
| 9 | Bartender: Kami no Glass | 35,031 | +220 | +0.63% | +220 | No | Week 1 |
| 10 | Jiisan Baasan Wakagaeru | 40,353 | +165 | +0.41% | +165 | No | Week 1 |
| 11 | Henjin no Salad Bowl | 14,510 | +163 | +1.14% | +163 | No | Week 1 |
| 12 | Kaii to Otome to Kamikakushi | 30,122 | +141 | +0.47% | +141 | No | Week 2 |
| 13 | Sasayaku You ni Koi wo Utau | 40,569 | +134 | +0.33% | +134 | No | Week 2 |
| 14 | Tonari no Youkai-san | 7,521 | +96 | +1.29% | +96 | No | Week 1 |
| 15 | Hibike! Euphonium 3 | 36,648 | +86 | +0.24% | +86 | Yes | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Girls Band Cry | 24,477 | 26,236 | +1,759 | +7.19% | No | Week 1 |
| 2 | Karasu wa Aruji wo Erabanai | 11,346 | 11,816 | +470 | +4.14% | No | Week 1 |
| 3 | Shuumatsu Train Doko e Iku? | 18,789 | 19,299 | +510 | +2.71% | No | Week 1 |
| 4 | Kenka Dokugaku | 15,088 | 15,381 | +293 | +1.94% | No | Week 2 |
| 5 | Yozakura-san Chi no Daisakusen | 34,920 | 35,435 | +515 | +1.47% | No | Week 1 |
| 6 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 70,336 | 71,356 | +1,020 | +1.45% | No | Week 1 |
| 7 | Yoru no Kurage wa Oyogenai | 35,931 | 36,402 | +471 | +1.31% | No | Week 1 |
| 8 | Tonari no Youkai-san | 7,425 | 7,521 | +96 | +1.29% | No | Week 1 |
| 9 | Henjin no Salad Bowl | 14,347 | 14,510 | +163 | +1.14% | No | Week 1 |
| 10 | Sentai Daishikkaku | 48,421 | 48,911 | +490 | +1.01% | No | Week 1 |
| 11 | Bartender: Kami no Glass | 34,811 | 35,031 | +220 | +0.63% | No | Week 1 |
| 12 | Kaii to Otome to Kamikakushi | 29,981 | 30,122 | +141 | +0.47% | No | Week 2 |
| 13 | Astro Note | 10,130 | 10,177 | +47 | +0.46% | No | Week 1 |
| 14 | Jiisan Baasan Wakagaeru | 40,188 | 40,353 | +165 | +0.41% | No | Week 1 |
| 15 | One Room, Hiatari Futsuu, Tenshi-tsuki. | 18,155 | 18,225 | +70 | +0.39% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Kaijuu 8-gou | 2,943 | +452 | +18.15% | 99,698 | No | Week 2 |
| 2 | Hibike! Euphonium 3 | 686 | +260 | +61.03% | 36,648 | Yes | Week 1 |
| 3 | Girls Band Cry | 953 | +244 | +34.41% | 26,236 | No | Week 1 |
| 4 | Wind Breaker | 1,579 | +195 | +14.09% | 59,460 | No | Week 1 |
| 5 | Date A Live V | 1,152 | +87 | +8.17% | 58,725 | Yes | Week 2 |
| 6 | Yoru no Kurage wa Oyogenai | 708 | +57 | +8.76% | 36,402 | No | Week 1 |
| 7 | Unnamed Memory | 404 | +56 | +16.09% | 38,511 | No | Week 2 |
| 8 | Tensei shitara Dainana Ouji Datta node, Kimama ni Majutsu wo Kiwamemasu | 738 | +47 | +6.80% | 29,425 | No | Week 1 |
| 9 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 561 | +45 | +8.72% | 29,741 | No | Week 2 |
| 10 | Ookami to Koushinryou: Merchant Meets the Wise Wolf | 952 | +39 | +4.27% | 71,356 | No | Week 1 |
| 11 | Tensei Kizoku, Kantei Skill de Nariagaru | 245 | +34 | +16.11% | 22,159 | No | Week 1 |
| 12 | Shuumatsu Train Doko e Iku? | 198 | +34 | +20.73% | 19,299 | No | Week 1 |
| 13 | Sentai Daishikkaku | 583 | +31 | +5.62% | 48,911 | No | Week 1 |
| 14 | Blue Archive the Animation | 974 | +29 | +3.07% | 21,872 | No | Week 1 |
| 15 | Tadaima, Okaeri | 260 | +26 | +11.11% | 12,141 | No | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Hibike! Euphonium 3 | 426 | 686 | +260 | +61.03% | Yes | Week 1 |
| 2 | Girls Band Cry | 709 | 953 | +244 | +34.41% | No | Week 1 |
| 3 | Shuumatsu Train Doko e Iku? | 164 | 198 | +34 | +20.73% | No | Week 1 |
| 4 | Karasu wa Aruji wo Erabanai | 79 | 95 | +16 | +20.25% | No | Week 1 |
| 5 | Kaijuu 8-gou | 2,491 | 2,943 | +452 | +18.15% | No | Week 2 |
| 6 | Shinigami Bocchan to Kuro Maid 3rd Season | 126 | 148 | +22 | +17.46% | Yes | Week 1 |
| 7 | Tensei Kizoku, Kantei Skill de Nariagaru | 211 | 245 | +34 | +16.11% | No | Week 1 |
| 8 | Unnamed Memory | 348 | 404 | +56 | +16.09% | No | Week 2 |
| 9 | Tonari no Youkai-san | 47 | 54 | +7 | +14.89% | No | Week 1 |
| 10 | Wind Breaker | 1,384 | 1,579 | +195 | +14.09% | No | Week 1 |
| 11 | Tadaima, Okaeri | 234 | 260 | +26 | +11.11% | No | Week 2 |
| 12 | Astro Note | 51 | 56 | +5 | +9.80% | No | Week 1 |
| 13 | Yoru no Kurage wa Oyogenai | 651 | 708 | +57 | +8.76% | No | Week 1 |
| 14 | Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 516 | 561 | +45 | +8.72% | No | Week 2 |
| 15 | Date A Live V | 1,065 | 1,152 | +87 | +8.17% | Yes | Week 2 |

## 3. Premiere Week Breakdown (Eligible Shows)
_Boundaries: **Week 1** `<= 2024-04-14`, **Week 2** `<= 2024-04-21`, **Week 3+** `> 2024-04-21` (after `2024-05-12` = Week 5 DQ risk), **TBA** = exact day unconfirmed._

### Week 1 (27 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Wind Breaker | 2024-04-04 | 59,460 | 1,579 | 13 | No | TBA |
| Tensei shitara Dainana Ouji Datta node, Kimama ni Majutsu wo Kiwamemasu | 2024-04-01 | 29,425 | 738 | 12 | No | TBA |
| Ookami to Koushinryou: Merchant Meets the Wise Wolf | 2024-04-01 | 71,356 | 952 | 25 | No | TBA |
| Maou no Ore ga Dorei Elf wo Yome ni Shitanda ga, Dou Medereba Ii? | 2024-04-04 | 31,450 | 526 | 12 | No | TBA |
| Re:Monster | 2024-04-01 | 19,429 | 355 | 12 | No | TBA |
| Tensei Kizoku, Kantei Skill de Nariagaru | 2024-04-07 | 22,159 | 245 | 12 | No | TBA |
| Sentai Daishikkaku | 2024-04-07 | 48,911 | 583 | 12 | No | TBA |
| Jiisan Baasan Wakagaeru | 2024-04-07 | 40,353 | 427 | 11 | No | TBA |
| Yoru no Kurage wa Oyogenai | 2024-04-06 | 36,402 | 708 | 12 | No | TBA |
| Mahouka Koukou no Rettousei 3rd Season | 2024-04-05 | 52,239 | 429 | 13 | Yes | TBA |
| Bartender: Kami no Glass | 2024-04-03 | 35,031 | 356 | 12 | No | TBA |
| Hananoi-kun to Koi no Yamai | 2024-04-04 | 35,608 | 402 | 12 | No | TBA |
| Yozakura-san Chi no Daisakusen | 2024-04-07 | 35,435 | 327 | 27 | No | TBA |
| Yuru Camp△ Season 3 | 2024-04-04 | 39,224 | 469 | 12 | Yes | TBA |
| Kami wa Game ni Ueteiru. | 2024-04-01 | 24,503 | 215 | 13 | No | TBA |
| One Room, Hiatari Futsuu, Tenshi-tsuki. | 2024-03-30 | 18,225 | 286 | 12 | No | TBA |
| Shuumatsu Train Doko e Iku? | 2024-04-01 | 19,299 | 198 | 12 | No | TBA |
| Henjin no Salad Bowl | 2024-04-04 | 14,510 | 108 | 12 | No | TBA |
| Girls Band Cry | 2024-04-05 | 26,236 | 953 | 13 | No | TBA |
| Blue Archive the Animation | 2024-04-07 | 21,872 | 974 | 12 | No | TBA |
| Hibike! Euphonium 3 | 2024-04-07 | 36,648 | 686 | 13 | Yes | TBA |
| Shinigami Bocchan to Kuro Maid 3rd Season | 2024-04-07 | 20,618 | 148 | 12 | Yes | TBA |
| Vampire Dormitory | 2024-04-07 | 14,315 | 174 | 12 | No | TBA |
| Astro Note | 2024-04-05 | 10,177 | 56 | 12 | No | TBA |
| Karasu wa Aruji wo Erabanai | 2024-04-06 | 11,816 | 95 | 20 | No | TBA |
| Tonari no Youkai-san | 2024-04-06 | 7,521 | 54 | 13 | No | TBA |
| Highspeed Etoile | 2024-04-05 | 8,192 | 85 | 12 | No | TBA |

### Week 2 (11 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Kaijuu 8-gou | 2024-04-13 | 99,698 | 2,943 | 12 | No | TBA |
| Lv2 kara Cheat datta Motoyuusha Kouho no Mattari Isekai Life | 2024-04-08 | 29,741 | 561 | 12 | No | TBA |
| Unnamed Memory | 2024-04-09 | 38,511 | 404 | 12 | No | TBA |
| Date A Live V | 2024-04-10 | 58,725 | 1,152 | 12 | Yes | TBA |
| Maou Gakuin no Futekigousha II: Shijou Saikyou no Maou no Shiso, Tensei shite Shison-tachi no Gakkou e Kayou Part 2 | 2024-04-12 | 101,462 | 807 | 12 | Yes | TBA |
| Kaii to Otome to Kamikakushi | 2024-04-10 | 30,122 | 225 | 12 | No | TBA |
| Kenka Dokugaku | 2024-04-10 | 15,381 | 223 | 12 | No | TBA |
| Kuroshitsuji: Kishuku Gakkou-hen | 2024-04-13 | 38,019 | 540 | 11 | No | TBA |
| Sasayaku You ni Koi wo Utau | 2024-04-13 | 40,569 | 710 | 12 | No | TBA |
| Seiyuu Radio no Uraomote | 2024-04-10 | 18,901 | 150 | 12 | No | TBA |
| Tadaima, Okaeri | 2024-04-08 | 12,141 | 260 | 12 | No | TBA |

### Week 3+ (0 eligible shows)
_None currently scheduled in this bucket._

### TBA (0 eligible shows)
_None currently scheduled in this bucket._

## 5. New & Changed Entries Since Previous Snapshot
_No new shows, removed entries, episode updates, premiere date changes, or eligibility changes since the previous snapshot._

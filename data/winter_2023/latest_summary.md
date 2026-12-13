# Winter 2023 FAL (FakeFAL) — Retrospective Season Summary

## Snapshot Overview
- **Season Folder:** `data/winter_2023/` (`retrospective_sheet` | status: `ended`)
- **Source Archive:** [Shared FAL Spreadsheet](https://docs.google.com/spreadsheets/d/13jNW6JUUPZXWEe1mcMq2PI2phpA30QghbAja5DqmST4) | Participants: `18` | Ace Cap: **`85,000`**
- **Latest Snapshot (UTC):** `2023-04-02T21:04:00Z`
- **Longitudinal History Preserved:** `14` total snapshots across `14` UTC day(s) (`2023-01-02T18:34:00Z` → `2023-04-02T21:04:00Z`, span `90.10` days / `2162.5` hours)
- **Tracked Winter 2023 Entries:** `50` total (`50` eligible, `0` borderline/verify, `0` blacklisted, `0` other ineligible)
- **Season Window (UTC):** `2023-01-01T22:00:00Z` → `2023-04-02T22:00:00Z` | Ace Cap = **`85,000`** Watching+Completed.
- **Full Longitudinal Datasets:** [`shows.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2023/shows.csv) (metadata) | [`history.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2023/history.csv) (slim append-only snapshots) | [`daily_growth.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2023/daily_growth.csv) (daily time-series) | [`fal_weekly.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2023/fal_weekly.csv) (weekly FAL points & discussion). Query arbitrary dates via `python scripts/query_history.py --season winter_2023 --days-ago 5`.

## 1. Leaderboard — FAL Eligible Shows (Ranked by Watching + Completed)

| # | Title (MAL ID) | Watching (W+C) | PTW | Dropped | Favs | Score | Seq? | Eps | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| 1 | [Tomo-chan wa Onnanoko!](https://myanimelist.net/anime/52305) (`52305`) | 168,982 | 74,974 | 5,104 | 1,747 | 7.90 | No | ? | Week 1 |
| 2 | [Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken](https://myanimelist.net/anime/50739) (`50739`) | 128,280 | 63,096 | 4,407 | 2,803 | 7.88 | No | ? | Week 1 |
| 3 | [Tokyo Revengers: Seiya Kessen-hen](https://myanimelist.net/anime/50608) (`50608`) | 127,070 | 115,957 | 4,563 | 1,891 | 7.73 | No | ? | Week 1 |
| 4 | [Ijiranaide, Nagatoro-san 2nd Attack](https://myanimelist.net/anime/50197) (`50197`) | 108,882 | 107,045 | 3,673 | 1,653 | 7.53 | No | ? | Week 1 |
| 5 | [Buddy Daddies](https://myanimelist.net/anime/53411) (`53411`) | 97,036 | 59,006 | 4,424 | 1,433 | 8.16 | No | ? | Week 1 |
| 6 | [NieR:Automata Ver1.1a](https://myanimelist.net/anime/51105) (`51105`) | 95,438 | 103,055 | 8,278 | 1,605 | 7.46 | No | ? | Week 1 |
| 7 | [Dungeon ni Deai wo Motomeru no wa Machigatteiru Darou ka IV: Fuka Shou - Yakusai-hen](https://myanimelist.net/anime/53111) (`53111`) | 93,067 | 46,803 | 711 | 955 | 8.25 | Yes | ? | Week 1 |
| 8 | [Tensei Oujo to Tensai Reijou no Mahou Kakumei](https://myanimelist.net/anime/52736) (`52736`) | 92,053 | 35,604 | 4,026 | 1,073 | 7.59 | No | ? | Week 1 |
| 9 | [Tondemo Skill de Isekai Hourou Meshi](https://myanimelist.net/anime/53446) (`53446`) | 91,378 | 32,362 | 2,456 | 858 | 7.71 | No | ? | Week 1 |
| 10 | [Saikyou Onmyouji no Isekai Tenseiki](https://myanimelist.net/anime/50932) (`50932`) | 86,547 | 29,031 | 2,767 | 549 | 7.23 | No | ? | Week 1 |
| 11 | [Bungou Stray Dogs 4th Season](https://myanimelist.net/anime/50330) (`50330`) | 83,014 | 114,357 | 980 | 2,306 | 8.51 | Yes | ? | Week 1 |
| 12 | [Koori Zokusei Danshi to Cool na Douryou Joshi](https://myanimelist.net/anime/52173) (`52173`) | 82,655 | 50,753 | 6,458 | 844 | 7.37 | No | ? | Week 1 |
| 13 | [Isekai Nonbiri Nouka](https://myanimelist.net/anime/51462) (`51462`) | 80,951 | 35,804 | 2,445 | 928 | 7.62 | No | ? | Week 1 |
| 14 | [Ningen Fushin no Boukensha-tachi ga Sekai wo Sukuu you desu](https://myanimelist.net/anime/49612) (`49612`) | 74,542 | 33,520 | 9,477 | 583 | 6.34 | No | ? | Week 1 |
| 15 | [Hyouken no Majutsushi ga Sekai wo Suberu](https://myanimelist.net/anime/51711) (`51711`) | 71,967 | 24,897 | 6,916 | 607 | 6.35 | No | ? | Week 1 |
| 16 | [Itai no wa Iya nano de Bougyoryoku ni Kyokufuri Shitai to Omoimasu. 2](https://myanimelist.net/anime/41514) (`41514`) | 69,593 | 102,975 | 3,139 | 1,102 | 7.33 | Yes | ? | Week 1 |
| 17 | [Eiyuu-ou, Bu wo Kiwameru Tame Tenseisu: Soshite, Sekai Saikyou no Minarai Kishi♀](https://myanimelist.net/anime/50481) (`50481`) | 66,582 | 29,178 | 5,235 | 504 | 6.61 | No | ? | Week 1 |
| 18 | [Benriya Saitou-san, Isekai ni Iku](https://myanimelist.net/anime/50854) (`50854`) | 66,292 | 29,601 | 4,330 | 431 | 7.54 | No | ? | Week 1 |
| 19 | [Kaiko sareta Ankoku Heishi (30-dai) no Slow na Second Life](https://myanimelist.net/anime/52446) (`52446`) | 63,857 | 24,105 | 3,394 | 368 | 7.06 | No | ? | Week 1 |
| 20 | [Oniichan wa Oshimai!](https://myanimelist.net/anime/51678) (`51678`) | 60,270 | 31,712 | 4,582 | 1,185 | 7.75 | No | ? | Week 1 |
| 21 | [Kubo-san wa Mob wo Yurusanai](https://myanimelist.net/anime/51815) (`51815`) | 59,907 | 58,421 | 3,789 | 904 | 7.59 | No | ? | Week 1 |
| 22 | [Trigun Stampede](https://myanimelist.net/anime/52093) (`52093`) | 58,842 | 49,015 | 3,769 | 989 | 7.82 | No | ? | Week 1 |
| 23 | [Spy Kyoushitsu](https://myanimelist.net/anime/51252) (`51252`) | 46,962 | 53,543 | 11,973 | 629 | 6.30 | No | ? | Week 1 |
| 24 | [Kyokou Suiri Season 2](https://myanimelist.net/anime/44204) (`44204`) | 42,795 | 77,289 | 1,613 | 501 | 7.36 | Yes | ? | Week 1 |
| 25 | [Inu ni Nattara Suki na Hito ni Hirowareta.](https://myanimelist.net/anime/51265) (`51265`) | 42,551 | 35,310 | 7,848 | 578 | 5.21 | No | ? | Week 1 |
| 26 | [Kami-tachi ni Hirowareta Otoko 2nd Season](https://myanimelist.net/anime/49109) (`49109`) | 41,929 | 37,599 | 1,845 | 687 | 6.77 | Yes | ? | Week 1 |
| 27 | [Rougo ni Sonaete Isekai de 8-manmai no Kinka wo Tamemasu](https://myanimelist.net/anime/52461) (`52461`) | 38,080 | 15,438 | 3,466 | 173 | 6.93 | No | ? | Week 1 |
| 28 | [Sugar Apple Fairy Tale](https://myanimelist.net/anime/49980) (`49980`) | 34,737 | 21,592 | 3,026 | 327 | 7.32 | No | ? | Week 1 |
| 29 | [Shin Shinka no Mi: Shiranai Uchi ni Kachigumi Jinsei](https://myanimelist.net/anime/51495) (`51495`) | 33,971 | 29,554 | 4,176 | 549 | 5.43 | No | ? | Week 1 |
| 30 | [Tsundere Akuyaku Reijou Liselotte to Jikkyou no Endou-kun to Kaisetsu no Kobayashi-san](https://myanimelist.net/anime/50652) (`50652`) | 33,883 | 27,194 | 3,058 | 297 | 7.24 | No | ? | Week 1 |
| 31 | [High Card](https://myanimelist.net/anime/49154) (`49154`) | 33,183 | 31,867 | 2,664 | 311 | 7.15 | No | ? | Week 1 |
| 32 | [Revenger](https://myanimelist.net/anime/53213) (`53213`) | 30,043 | 22,652 | 5,042 | 217 | 6.68 | No | ? | Week 1 |
| 33 | [Ayakashi Triangle](https://myanimelist.net/anime/50606) (`50606`) | 18,805 | 23,495 | 3,411 | 222 | 6.43 | No | ? | Week 1 |
| 34 | [Mononogatari](https://myanimelist.net/anime/50384) (`50384`) | 17,874 | 16,892 | 2,067 | 142 | 7.13 | No | ? | Week 1 |
| 35 | [Ars no Kyojuu](https://myanimelist.net/anime/53179) (`53179`) | 17,002 | 14,493 | 3,968 | 84 | 6.16 | No | ? | Week 1 |
| 36 | [Ooyukiumi no Kaina](https://myanimelist.net/anime/50864) (`50864`) | 15,522 | 21,213 | 2,187 | 149 | 6.70 | No | ? | Week 1 |
| 37 | [Tsurune: Tsunagari no Issha](https://myanimelist.net/anime/52826) (`52826`) | 14,751 | 21,497 | 725 | 256 | 8.05 | No | ? | Week 1 |
| 38 | [Nokemono-tachi no Yoru](https://myanimelist.net/anime/52274) (`52274`) | 14,478 | 11,985 | 2,754 | 96 | 6.62 | No | ? | Week 1 |
| 39 | [Hikari no Ou](https://myanimelist.net/anime/43760) (`43760`) | 14,067 | 17,973 | 2,814 | 82 | 6.44 | No | ? | Week 1 |
| 40 | [The Legend of Heroes: Sen no Kiseki - Northern War](https://myanimelist.net/anime/48441) (`48441`) | 11,823 | 13,636 | 3,411 | 112 | 5.71 | No | ? | Week 1 |
| 41 | [Kyuuketsuki Sugu Shinu 2](https://myanimelist.net/anime/50287) (`50287`) | 11,798 | 12,290 | 530 | 96 | 7.43 | Yes | ? | Week 1 |
| 42 | [Mou Ippon!](https://myanimelist.net/anime/49376) (`49376`) | 7,406 | 7,505 | 1,427 | 29 | 6.99 | No | ? | Week 1 |
| 43 | [Nijiyon Animation](https://myanimelist.net/anime/53077) (`53077`) | 5,102 | 3,778 | 508 | 40 | 6.80 | No | ? | Week 1 |
| 44 | [D4DJ All Mix](https://myanimelist.net/anime/51586) (`51586`) | 4,605 | 4,367 | 363 | 77 | 7.41 | No | ? | Week 1 |
| 45 | [Technoroid: Overmind](https://myanimelist.net/anime/50284) (`50284`) | 3,834 | 6,403 | 1,619 | 67 | 6.43 | No | ? | Week 1 |
| 46 | [UniteUp!](https://myanimelist.net/anime/53132) (`53132`) | 3,127 | 3,082 | 632 | 57 | 6.85 | No | ? | Week 1 |
| 47 | [Majutsushi Orphen Hagure Tabi: Urbanrama-hen](https://myanimelist.net/anime/53162) (`53162`) | 3,073 | 7,916 | 378 | 51 | 6.21 | No | ? | Week 1 |
| 48 | [Cardfight!! Vanguard: will+Dress Season 2](https://myanimelist.net/anime/49820) (`49820`) | 950 | 1,989 | 153 | 14 | 6.72 | Yes | ? | Week 1 |
| 49 | [Flaglia: Natsuyasumi no Monogatari](https://myanimelist.net/anime/53424) (`53424`) | 354 | 3,656 | 113 | 31 | — | No | ? | Week 1 |
| 50 | [KJ File 2nd Season](https://myanimelist.net/anime/53231) (`53231`) | 153 | 1,203 | 97 | 11 | — | Yes | ? | Week 1 |

## 2. Growth Velocity Tables (Eligible Shows)
_Legend: 🔥 = annualized weekly pace >= 5,000 PTW/wk (breakout trigger); ⭐ = >= 2,000 PTW/wk (watchlist trigger)._

### 24-Hour Growth
_Insufficient history for 24-hour growth (need snapshot >= 12h old; current span: 2162.5h across 14 snapshot(s))._

### 3-Day Growth
_Insufficient history for 3-day growth (need snapshot >= 48h old; current span: 2162.5h across 14 snapshot(s))._

### 7-Day Growth (vs. `2023-03-26T22:00:00Z`, Δ `167.1h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 59,006 | +1,704 | +2.97% | +1,714 | No | Week 1 |
| 2 | Trigun Stampede | 49,015 | +1,143 | +2.39% | +1,149 | No | Week 1 |
| 3 | NieR:Automata Ver1.1a | 103,055 | +940 | +0.92% | +945 | No | Week 1 |
| 4 | High Card | 31,867 | +793 | +2.55% | +797 | No | Week 1 |
| 5 | Kubo-san wa Mob wo Yurusanai | 58,421 | +763 | +1.32% | +767 | No | Week 1 |
| 6 | Tsurune: Tsunagari no Issha | 21,497 | +483 | +2.30% | +486 | No | Week 1 |
| 7 | Mononogatari | 16,892 | +465 | +2.83% | +468 | No | Week 1 |
| 8 | Sugar Apple Fairy Tale | 21,592 | +428 | +2.02% | +430 | No | Week 1 |
| 9 | Oniichan wa Oshimai! | 31,712 | +330 | +1.05% | +332 | No | Week 1 |
| 10 | Revenger | 22,652 | +265 | +1.18% | +266 | No | Week 1 |
| 11 | Ayakashi Triangle | 23,495 | +255 | +1.10% | +256 | No | Week 1 |
| 12 | Koori Zokusei Danshi to Cool na Douryou Joshi | 50,753 | +212 | +0.42% | +213 | No | Week 1 |
| 13 | Nokemono-tachi no Yoru | 11,985 | +196 | +1.66% | +197 | No | Week 1 |
| 14 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 35,604 | +180 | +0.51% | +181 | No | Week 1 |
| 15 | Tsundere Akuyaku Reijou Liselotte to Jikkyou no Endou-kun to Kaisetsu no Kobayashi-san | 27,194 | +164 | +0.61% | +165 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 57,302 | 59,006 | +1,704 | +2.97% | No | Week 1 |
| 2 | Mononogatari | 16,427 | 16,892 | +465 | +2.83% | No | Week 1 |
| 3 | High Card | 31,074 | 31,867 | +793 | +2.55% | No | Week 1 |
| 4 | Trigun Stampede | 47,872 | 49,015 | +1,143 | +2.39% | No | Week 1 |
| 5 | Tsurune: Tsunagari no Issha | 21,014 | 21,497 | +483 | +2.30% | No | Week 1 |
| 6 | Sugar Apple Fairy Tale | 21,164 | 21,592 | +428 | +2.02% | No | Week 1 |
| 7 | Majutsushi Orphen Hagure Tabi: Urbanrama-hen | 7,770 | 7,916 | +146 | +1.88% | No | Week 1 |
| 8 | UniteUp! | 3,026 | 3,082 | +56 | +1.85% | No | Week 1 |
| 9 | Nokemono-tachi no Yoru | 11,789 | 11,985 | +196 | +1.66% | No | Week 1 |
| 10 | Mou Ippon! | 7,386 | 7,505 | +119 | +1.61% | No | Week 1 |
| 11 | KJ File 2nd Season | 1,186 | 1,203 | +17 | +1.43% | Yes | Week 1 |
| 12 | Kubo-san wa Mob wo Yurusanai | 57,658 | 58,421 | +763 | +1.32% | No | Week 1 |
| 13 | Revenger | 22,387 | 22,652 | +265 | +1.18% | No | Week 1 |
| 14 | Ayakashi Triangle | 23,240 | 23,495 | +255 | +1.10% | No | Week 1 |
| 15 | Technoroid: Overmind | 6,334 | 6,403 | +69 | +1.09% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Tomo-chan wa Onnanoko! | 1,747 | +270 | +18.28% | 74,974 | No | Week 1 |
| 2 | Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | 2,803 | +260 | +10.22% | 63,096 | No | Week 1 |
| 3 | Buddy Daddies | 1,433 | +246 | +20.72% | 59,006 | No | Week 1 |
| 4 | Trigun Stampede | 989 | +131 | +15.27% | 49,015 | No | Week 1 |
| 5 | Bungou Stray Dogs 4th Season | 2,306 | +128 | +5.88% | 114,357 | Yes | Week 1 |
| 6 | Tondemo Skill de Isekai Hourou Meshi | 858 | +120 | +16.26% | 32,362 | No | Week 1 |
| 7 | Oniichan wa Oshimai! | 1,185 | +91 | +8.32% | 31,712 | No | Week 1 |
| 8 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 1,073 | +65 | +6.45% | 35,604 | No | Week 1 |
| 9 | Benriya Saitou-san, Isekai ni Iku | 431 | +65 | +17.76% | 29,601 | No | Week 1 |
| 10 | Isekai Nonbiri Nouka | 928 | +49 | +5.57% | 35,804 | No | Week 1 |
| 11 | Tokyo Revengers: Seiya Kessen-hen | 1,891 | +47 | +2.55% | 115,957 | No | Week 1 |
| 12 | Dungeon ni Deai wo Motomeru no wa Machigatteiru Darou ka IV: Fuka Shou - Yakusai-hen | 955 | +39 | +4.26% | 46,803 | Yes | Week 1 |
| 13 | Koori Zokusei Danshi to Cool na Douryou Joshi | 844 | +32 | +3.94% | 50,753 | No | Week 1 |
| 14 | Eiyuu-ou, Bu wo Kiwameru Tame Tenseisu: Soshite, Sekai Saikyou no Minarai Kishi♀ | 504 | +31 | +6.55% | 29,178 | No | Week 1 |
| 15 | Tsurune: Tsunagari no Issha | 256 | +31 | +13.78% | 21,497 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 1,187 | 1,433 | +246 | +20.72% | No | Week 1 |
| 2 | Tomo-chan wa Onnanoko! | 1,477 | 1,747 | +270 | +18.28% | No | Week 1 |
| 3 | Benriya Saitou-san, Isekai ni Iku | 366 | 431 | +65 | +17.76% | No | Week 1 |
| 4 | Tondemo Skill de Isekai Hourou Meshi | 738 | 858 | +120 | +16.26% | No | Week 1 |
| 5 | Trigun Stampede | 858 | 989 | +131 | +15.27% | No | Week 1 |
| 6 | Tsurune: Tsunagari no Issha | 225 | 256 | +31 | +13.78% | No | Week 1 |
| 7 | Kyuuketsuki Sugu Shinu 2 | 85 | 96 | +11 | +12.94% | Yes | Week 1 |
| 8 | Mou Ippon! | 26 | 29 | +3 | +11.54% | No | Week 1 |
| 9 | Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | 2,543 | 2,803 | +260 | +10.22% | No | Week 1 |
| 10 | D4DJ All Mix | 70 | 77 | +7 | +10.00% | No | Week 1 |
| 11 | Oniichan wa Oshimai! | 1,094 | 1,185 | +91 | +8.32% | No | Week 1 |
| 12 | Rougo ni Sonaete Isekai de 8-manmai no Kinka wo Tamemasu | 160 | 173 | +13 | +8.12% | No | Week 1 |
| 13 | Technoroid: Overmind | 62 | 67 | +5 | +8.06% | No | Week 1 |
| 14 | Sugar Apple Fairy Tale | 303 | 327 | +24 | +7.92% | No | Week 1 |
| 15 | High Card | 289 | 311 | +22 | +7.61% | No | Week 1 |

### 14-Day Growth (vs. `2023-03-19T22:12:00Z`, Δ `334.9h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 59,006 | +3,347 | +6.01% | +1,679 | No | Week 1 |
| 2 | NieR:Automata Ver1.1a | 103,055 | +2,275 | +2.26% | +1,141 | No | Week 1 |
| 3 | Trigun Stampede | 49,015 | +2,094 | +4.46% | +1,051 | No | Week 1 |
| 4 | High Card | 31,867 | +1,714 | +5.68% | +860 | No | Week 1 |
| 5 | Kubo-san wa Mob wo Yurusanai | 58,421 | +1,532 | +2.69% | +769 | No | Week 1 |
| 6 | Tsurune: Tsunagari no Issha | 21,497 | +1,025 | +5.01% | +514 | No | Week 1 |
| 7 | Sugar Apple Fairy Tale | 21,592 | +994 | +4.83% | +499 | No | Week 1 |
| 8 | Mononogatari | 16,892 | +949 | +5.95% | +476 | No | Week 1 |
| 9 | Oniichan wa Oshimai! | 31,712 | +656 | +2.11% | +329 | No | Week 1 |
| 10 | Revenger | 22,652 | +600 | +2.72% | +301 | No | Week 1 |
| 11 | Ayakashi Triangle | 23,495 | +583 | +2.54% | +292 | No | Week 1 |
| 12 | Nokemono-tachi no Yoru | 11,985 | +431 | +3.73% | +216 | No | Week 1 |
| 13 | Benriya Saitou-san, Isekai ni Iku | 29,601 | +405 | +1.39% | +203 | No | Week 1 |
| 14 | Spy Kyoushitsu | 53,543 | +337 | +0.63% | +169 | No | Week 1 |
| 15 | Tsundere Akuyaku Reijou Liselotte to Jikkyou no Endou-kun to Kaisetsu no Kobayashi-san | 27,194 | +320 | +1.19% | +161 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 55,659 | 59,006 | +3,347 | +6.01% | No | Week 1 |
| 2 | Mononogatari | 15,943 | 16,892 | +949 | +5.95% | No | Week 1 |
| 3 | High Card | 30,153 | 31,867 | +1,714 | +5.68% | No | Week 1 |
| 4 | Tsurune: Tsunagari no Issha | 20,472 | 21,497 | +1,025 | +5.01% | No | Week 1 |
| 5 | Sugar Apple Fairy Tale | 20,598 | 21,592 | +994 | +4.83% | No | Week 1 |
| 6 | Trigun Stampede | 46,921 | 49,015 | +2,094 | +4.46% | No | Week 1 |
| 7 | UniteUp! | 2,953 | 3,082 | +129 | +4.37% | No | Week 1 |
| 8 | Nokemono-tachi no Yoru | 11,554 | 11,985 | +431 | +3.73% | No | Week 1 |
| 9 | Majutsushi Orphen Hagure Tabi: Urbanrama-hen | 7,664 | 7,916 | +252 | +3.29% | No | Week 1 |
| 10 | Mou Ippon! | 7,272 | 7,505 | +233 | +3.20% | No | Week 1 |
| 11 | KJ File 2nd Season | 1,167 | 1,203 | +36 | +3.08% | Yes | Week 1 |
| 12 | Revenger | 22,052 | 22,652 | +600 | +2.72% | No | Week 1 |
| 13 | Kubo-san wa Mob wo Yurusanai | 56,889 | 58,421 | +1,532 | +2.69% | No | Week 1 |
| 14 | Ayakashi Triangle | 22,912 | 23,495 | +583 | +2.54% | No | Week 1 |
| 15 | Technoroid: Overmind | 6,253 | 6,403 | +150 | +2.40% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | 2,803 | +668 | +31.29% | 63,096 | No | Week 1 |
| 2 | Tomo-chan wa Onnanoko! | 1,747 | +419 | +31.55% | 74,974 | No | Week 1 |
| 3 | Buddy Daddies | 1,433 | +333 | +30.27% | 59,006 | No | Week 1 |
| 4 | Trigun Stampede | 989 | +294 | +42.30% | 49,015 | No | Week 1 |
| 5 | Oniichan wa Oshimai! | 1,185 | +286 | +31.81% | 31,712 | No | Week 1 |
| 6 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 1,073 | +280 | +35.31% | 35,604 | No | Week 1 |
| 7 | Bungou Stray Dogs 4th Season | 2,306 | +213 | +10.18% | 114,357 | Yes | Week 1 |
| 8 | Isekai Nonbiri Nouka | 928 | +188 | +25.41% | 35,804 | No | Week 1 |
| 9 | Tondemo Skill de Isekai Hourou Meshi | 858 | +180 | +26.55% | 32,362 | No | Week 1 |
| 10 | Dungeon ni Deai wo Motomeru no wa Machigatteiru Darou ka IV: Fuka Shou - Yakusai-hen | 955 | +121 | +14.51% | 46,803 | Yes | Week 1 |
| 11 | Koori Zokusei Danshi to Cool na Douryou Joshi | 844 | +110 | +14.99% | 50,753 | No | Week 1 |
| 12 | Benriya Saitou-san, Isekai ni Iku | 431 | +108 | +33.44% | 29,601 | No | Week 1 |
| 13 | Tokyo Revengers: Seiya Kessen-hen | 1,891 | +95 | +5.29% | 115,957 | No | Week 1 |
| 14 | Ijiranaide, Nagatoro-san 2nd Attack | 1,653 | +59 | +3.70% | 107,045 | No | Week 1 |
| 15 | Tsurune: Tsunagari no Issha | 256 | +59 | +29.95% | 21,497 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Trigun Stampede | 695 | 989 | +294 | +42.30% | No | Week 1 |
| 2 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 793 | 1,073 | +280 | +35.31% | No | Week 1 |
| 3 | Benriya Saitou-san, Isekai ni Iku | 323 | 431 | +108 | +33.44% | No | Week 1 |
| 4 | Oniichan wa Oshimai! | 899 | 1,185 | +286 | +31.81% | No | Week 1 |
| 5 | Tomo-chan wa Onnanoko! | 1,328 | 1,747 | +419 | +31.55% | No | Week 1 |
| 6 | Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | 2,135 | 2,803 | +668 | +31.29% | No | Week 1 |
| 7 | Buddy Daddies | 1,100 | 1,433 | +333 | +30.27% | No | Week 1 |
| 8 | Tsurune: Tsunagari no Issha | 197 | 256 | +59 | +29.95% | No | Week 1 |
| 9 | Rougo ni Sonaete Isekai de 8-manmai no Kinka wo Tamemasu | 135 | 173 | +38 | +28.15% | No | Week 1 |
| 10 | Tondemo Skill de Isekai Hourou Meshi | 678 | 858 | +180 | +26.55% | No | Week 1 |
| 11 | Isekai Nonbiri Nouka | 740 | 928 | +188 | +25.41% | No | Week 1 |
| 12 | Mou Ippon! | 24 | 29 | +5 | +20.83% | No | Week 1 |
| 13 | Sugar Apple Fairy Tale | 277 | 327 | +50 | +18.05% | No | Week 1 |
| 14 | Kyuuketsuki Sugu Shinu 2 | 82 | 96 | +14 | +17.07% | Yes | Week 1 |
| 15 | Koori Zokusei Danshi to Cool na Douryou Joshi | 734 | 844 | +110 | +14.99% | No | Week 1 |

### Cumulative Growth Since First Snapshot (90.1 days) (vs. `2023-01-02T18:34:00Z`, Δ `2162.5h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies ⭐ | 59,006 | +36,109 | +157.70% | +2,805 | No | Week 1 |
| 2 | High Card | 31,867 | +18,420 | +136.98% | +1,431 | No | Week 1 |
| 3 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 35,604 | +17,245 | +93.93% | +1,340 | No | Week 1 |
| 4 | Tondemo Skill de Isekai Hourou Meshi | 32,362 | +12,325 | +61.51% | +958 | No | Week 1 |
| 5 | Trigun Stampede | 49,015 | +11,741 | +31.50% | +912 | No | Week 1 |
| 6 | Koori Zokusei Danshi to Cool na Douryou Joshi | 50,753 | +10,592 | +26.37% | +823 | No | Week 1 |
| 7 | Sugar Apple Fairy Tale | 21,592 | +8,258 | +61.93% | +642 | No | Week 1 |
| 8 | Ningen Fushin no Boukensha-tachi ga Sekai wo Sukuu you desu | 33,520 | +7,069 | +26.72% | +549 | No | Week 1 |
| 9 | Kubo-san wa Mob wo Yurusanai | 58,421 | +7,008 | +13.63% | +544 | No | Week 1 |
| 10 | Revenger | 22,652 | +6,842 | +43.28% | +532 | No | Week 1 |
| 11 | Benriya Saitou-san, Isekai ni Iku | 29,601 | +6,360 | +27.37% | +494 | No | Week 1 |
| 12 | Tomo-chan wa Onnanoko! | 74,974 | +5,815 | +8.41% | +452 | No | Week 1 |
| 13 | Isekai Nonbiri Nouka | 35,804 | +5,654 | +18.75% | +439 | No | Week 1 |
| 14 | Saikyou Onmyouji no Isekai Tenseiki | 29,031 | +5,534 | +23.55% | +430 | No | Week 1 |
| 15 | NieR:Automata Ver1.1a | 103,055 | +5,214 | +5.33% | +405 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 22,897 | 59,006 | +36,109 | +157.70% | No | Week 1 |
| 2 | High Card | 13,447 | 31,867 | +18,420 | +136.98% | No | Week 1 |
| 3 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 18,359 | 35,604 | +17,245 | +93.93% | No | Week 1 |
| 4 | KJ File 2nd Season | 705 | 1,203 | +498 | +70.64% | Yes | Week 1 |
| 5 | Flaglia: Natsuyasumi no Monogatari | 2,165 | 3,656 | +1,491 | +68.87% | No | Week 1 |
| 6 | Sugar Apple Fairy Tale | 13,334 | 21,592 | +8,258 | +61.93% | No | Week 1 |
| 7 | Tondemo Skill de Isekai Hourou Meshi | 20,037 | 32,362 | +12,325 | +61.51% | No | Week 1 |
| 8 | UniteUp! | 2,042 | 3,082 | +1,040 | +50.93% | No | Week 1 |
| 9 | Revenger | 15,810 | 22,652 | +6,842 | +43.28% | No | Week 1 |
| 10 | Hikari no Ou | 13,285 | 17,973 | +4,688 | +35.29% | No | Week 1 |
| 11 | Trigun Stampede | 37,274 | 49,015 | +11,741 | +31.50% | No | Week 1 |
| 12 | Nokemono-tachi no Yoru | 9,226 | 11,985 | +2,759 | +29.90% | No | Week 1 |
| 13 | Cardfight!! Vanguard: will+Dress Season 2 | 1,538 | 1,989 | +451 | +29.32% | Yes | Week 1 |
| 14 | Majutsushi Orphen Hagure Tabi: Urbanrama-hen | 6,173 | 7,916 | +1,743 | +28.24% | No | Week 1 |
| 15 | Benriya Saitou-san, Isekai ni Iku | 23,241 | 29,601 | +6,360 | +27.37% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | 2,803 | +2,191 | +358.01% | 63,096 | No | Week 1 |
| 2 | Tomo-chan wa Onnanoko! | 1,747 | +1,380 | +376.02% | 74,974 | No | Week 1 |
| 3 | Buddy Daddies | 1,433 | +1,332 | +1318.81% | 59,006 | No | Week 1 |
| 4 | Bungou Stray Dogs 4th Season | 2,306 | +1,257 | +119.83% | 114,357 | Yes | Week 1 |
| 5 | Tokyo Revengers: Seiya Kessen-hen | 1,891 | +1,067 | +129.49% | 115,957 | No | Week 1 |
| 6 | NieR:Automata Ver1.1a | 1,605 | +1,011 | +170.20% | 103,055 | No | Week 1 |
| 7 | Oniichan wa Oshimai! | 1,185 | +957 | +419.74% | 31,712 | No | Week 1 |
| 8 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 1,073 | +921 | +605.92% | 35,604 | No | Week 1 |
| 9 | Trigun Stampede | 989 | +788 | +392.04% | 49,015 | No | Week 1 |
| 10 | Tondemo Skill de Isekai Hourou Meshi | 858 | +771 | +886.21% | 32,362 | No | Week 1 |
| 11 | Dungeon ni Deai wo Motomeru no wa Machigatteiru Darou ka IV: Fuka Shou - Yakusai-hen | 955 | +748 | +361.35% | 46,803 | Yes | Week 1 |
| 12 | Isekai Nonbiri Nouka | 928 | +732 | +373.47% | 35,804 | No | Week 1 |
| 13 | Ijiranaide, Nagatoro-san 2nd Attack | 1,653 | +662 | +66.80% | 107,045 | No | Week 1 |
| 14 | Koori Zokusei Danshi to Cool na Douryou Joshi | 844 | +627 | +288.94% | 50,753 | No | Week 1 |
| 15 | Kubo-san wa Mob wo Yurusanai | 904 | +504 | +126.00% | 58,421 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 101 | 1,433 | +1,332 | +1318.81% | No | Week 1 |
| 2 | Tondemo Skill de Isekai Hourou Meshi | 87 | 858 | +771 | +886.21% | No | Week 1 |
| 3 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 152 | 1,073 | +921 | +605.92% | No | Week 1 |
| 4 | Benriya Saitou-san, Isekai ni Iku | 63 | 431 | +368 | +584.13% | No | Week 1 |
| 5 | Sugar Apple Fairy Tale | 52 | 327 | +275 | +528.85% | No | Week 1 |
| 6 | High Card | 57 | 311 | +254 | +445.61% | No | Week 1 |
| 7 | Kaiko sareta Ankoku Heishi (30-dai) no Slow na Second Life | 68 | 368 | +300 | +441.18% | No | Week 1 |
| 8 | Oniichan wa Oshimai! | 228 | 1,185 | +957 | +419.74% | No | Week 1 |
| 9 | Trigun Stampede | 201 | 989 | +788 | +392.04% | No | Week 1 |
| 10 | Saikyou Onmyouji no Isekai Tenseiki | 114 | 549 | +435 | +381.58% | No | Week 1 |
| 11 | Ooyukiumi no Kaina | 31 | 149 | +118 | +380.65% | No | Week 1 |
| 12 | Tomo-chan wa Onnanoko! | 367 | 1,747 | +1,380 | +376.02% | No | Week 1 |
| 13 | Isekai Nonbiri Nouka | 196 | 928 | +732 | +373.47% | No | Week 1 |
| 14 | Dungeon ni Deai wo Motomeru no wa Machigatteiru Darou ka IV: Fuka Shou - Yakusai-hen | 207 | 955 | +748 | +361.35% | Yes | Week 1 |
| 15 | Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | 612 | 2,803 | +2,191 | +358.01% | No | Week 1 |

### Since Prior Snapshot (167.1h) (vs. `2023-03-26T22:00:00Z`, Δ `167.1h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 59,006 | +1,704 | +2.97% | +1,714 | No | Week 1 |
| 2 | Trigun Stampede | 49,015 | +1,143 | +2.39% | +1,149 | No | Week 1 |
| 3 | NieR:Automata Ver1.1a | 103,055 | +940 | +0.92% | +945 | No | Week 1 |
| 4 | High Card | 31,867 | +793 | +2.55% | +797 | No | Week 1 |
| 5 | Kubo-san wa Mob wo Yurusanai | 58,421 | +763 | +1.32% | +767 | No | Week 1 |
| 6 | Tsurune: Tsunagari no Issha | 21,497 | +483 | +2.30% | +486 | No | Week 1 |
| 7 | Mononogatari | 16,892 | +465 | +2.83% | +468 | No | Week 1 |
| 8 | Sugar Apple Fairy Tale | 21,592 | +428 | +2.02% | +430 | No | Week 1 |
| 9 | Oniichan wa Oshimai! | 31,712 | +330 | +1.05% | +332 | No | Week 1 |
| 10 | Revenger | 22,652 | +265 | +1.18% | +266 | No | Week 1 |
| 11 | Ayakashi Triangle | 23,495 | +255 | +1.10% | +256 | No | Week 1 |
| 12 | Koori Zokusei Danshi to Cool na Douryou Joshi | 50,753 | +212 | +0.42% | +213 | No | Week 1 |
| 13 | Nokemono-tachi no Yoru | 11,985 | +196 | +1.66% | +197 | No | Week 1 |
| 14 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 35,604 | +180 | +0.51% | +181 | No | Week 1 |
| 15 | Tsundere Akuyaku Reijou Liselotte to Jikkyou no Endou-kun to Kaisetsu no Kobayashi-san | 27,194 | +164 | +0.61% | +165 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 57,302 | 59,006 | +1,704 | +2.97% | No | Week 1 |
| 2 | Mononogatari | 16,427 | 16,892 | +465 | +2.83% | No | Week 1 |
| 3 | High Card | 31,074 | 31,867 | +793 | +2.55% | No | Week 1 |
| 4 | Trigun Stampede | 47,872 | 49,015 | +1,143 | +2.39% | No | Week 1 |
| 5 | Tsurune: Tsunagari no Issha | 21,014 | 21,497 | +483 | +2.30% | No | Week 1 |
| 6 | Sugar Apple Fairy Tale | 21,164 | 21,592 | +428 | +2.02% | No | Week 1 |
| 7 | Majutsushi Orphen Hagure Tabi: Urbanrama-hen | 7,770 | 7,916 | +146 | +1.88% | No | Week 1 |
| 8 | UniteUp! | 3,026 | 3,082 | +56 | +1.85% | No | Week 1 |
| 9 | Nokemono-tachi no Yoru | 11,789 | 11,985 | +196 | +1.66% | No | Week 1 |
| 10 | Mou Ippon! | 7,386 | 7,505 | +119 | +1.61% | No | Week 1 |
| 11 | KJ File 2nd Season | 1,186 | 1,203 | +17 | +1.43% | Yes | Week 1 |
| 12 | Kubo-san wa Mob wo Yurusanai | 57,658 | 58,421 | +763 | +1.32% | No | Week 1 |
| 13 | Revenger | 22,387 | 22,652 | +265 | +1.18% | No | Week 1 |
| 14 | Ayakashi Triangle | 23,240 | 23,495 | +255 | +1.10% | No | Week 1 |
| 15 | Technoroid: Overmind | 6,334 | 6,403 | +69 | +1.09% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Tomo-chan wa Onnanoko! | 1,747 | +270 | +18.28% | 74,974 | No | Week 1 |
| 2 | Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | 2,803 | +260 | +10.22% | 63,096 | No | Week 1 |
| 3 | Buddy Daddies | 1,433 | +246 | +20.72% | 59,006 | No | Week 1 |
| 4 | Trigun Stampede | 989 | +131 | +15.27% | 49,015 | No | Week 1 |
| 5 | Bungou Stray Dogs 4th Season | 2,306 | +128 | +5.88% | 114,357 | Yes | Week 1 |
| 6 | Tondemo Skill de Isekai Hourou Meshi | 858 | +120 | +16.26% | 32,362 | No | Week 1 |
| 7 | Oniichan wa Oshimai! | 1,185 | +91 | +8.32% | 31,712 | No | Week 1 |
| 8 | Tensei Oujo to Tensai Reijou no Mahou Kakumei | 1,073 | +65 | +6.45% | 35,604 | No | Week 1 |
| 9 | Benriya Saitou-san, Isekai ni Iku | 431 | +65 | +17.76% | 29,601 | No | Week 1 |
| 10 | Isekai Nonbiri Nouka | 928 | +49 | +5.57% | 35,804 | No | Week 1 |
| 11 | Tokyo Revengers: Seiya Kessen-hen | 1,891 | +47 | +2.55% | 115,957 | No | Week 1 |
| 12 | Dungeon ni Deai wo Motomeru no wa Machigatteiru Darou ka IV: Fuka Shou - Yakusai-hen | 955 | +39 | +4.26% | 46,803 | Yes | Week 1 |
| 13 | Koori Zokusei Danshi to Cool na Douryou Joshi | 844 | +32 | +3.94% | 50,753 | No | Week 1 |
| 14 | Eiyuu-ou, Bu wo Kiwameru Tame Tenseisu: Soshite, Sekai Saikyou no Minarai Kishi♀ | 504 | +31 | +6.55% | 29,178 | No | Week 1 |
| 15 | Tsurune: Tsunagari no Issha | 256 | +31 | +13.78% | 21,497 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Buddy Daddies | 1,187 | 1,433 | +246 | +20.72% | No | Week 1 |
| 2 | Tomo-chan wa Onnanoko! | 1,477 | 1,747 | +270 | +18.28% | No | Week 1 |
| 3 | Benriya Saitou-san, Isekai ni Iku | 366 | 431 | +65 | +17.76% | No | Week 1 |
| 4 | Tondemo Skill de Isekai Hourou Meshi | 738 | 858 | +120 | +16.26% | No | Week 1 |
| 5 | Trigun Stampede | 858 | 989 | +131 | +15.27% | No | Week 1 |
| 6 | Tsurune: Tsunagari no Issha | 225 | 256 | +31 | +13.78% | No | Week 1 |
| 7 | Kyuuketsuki Sugu Shinu 2 | 85 | 96 | +11 | +12.94% | Yes | Week 1 |
| 8 | Mou Ippon! | 26 | 29 | +3 | +11.54% | No | Week 1 |
| 9 | Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | 2,543 | 2,803 | +260 | +10.22% | No | Week 1 |
| 10 | D4DJ All Mix | 70 | 77 | +7 | +10.00% | No | Week 1 |
| 11 | Oniichan wa Oshimai! | 1,094 | 1,185 | +91 | +8.32% | No | Week 1 |
| 12 | Rougo ni Sonaete Isekai de 8-manmai no Kinka wo Tamemasu | 160 | 173 | +13 | +8.12% | No | Week 1 |
| 13 | Technoroid: Overmind | 62 | 67 | +5 | +8.06% | No | Week 1 |
| 14 | Sugar Apple Fairy Tale | 303 | 327 | +24 | +7.92% | No | Week 1 |
| 15 | High Card | 289 | 311 | +22 | +7.61% | No | Week 1 |

## 3. Premiere Week Breakdown (Eligible Shows)
_Boundaries: **Week 1** `<= 2023-01-08`, **Week 2** `<= 2023-01-15`, **Week 3+** `> 2023-01-15` (after `2023-02-05` = Week 5 DQ risk), **TBA** = exact day unconfirmed._

### Week 1 (50 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Tomo-chan wa Onnanoko! | TBA | 74,974 | 1,747 | ? | No | TBA |
| Otonari no Tenshi-sama ni Itsunomanika Dame Ningen ni Sareteita Ken | TBA | 63,096 | 2,803 | ? | No | TBA |
| Tokyo Revengers: Seiya Kessen-hen | TBA | 115,957 | 1,891 | ? | No | TBA |
| Ijiranaide, Nagatoro-san 2nd Attack | TBA | 107,045 | 1,653 | ? | No | TBA |
| Buddy Daddies | TBA | 59,006 | 1,433 | ? | No | TBA |
| NieR:Automata Ver1.1a | TBA | 103,055 | 1,605 | ? | No | TBA |
| Dungeon ni Deai wo Motomeru no wa Machigatteiru Darou ka IV: Fuka Shou - Yakusai-hen | TBA | 46,803 | 955 | ? | Yes | TBA |
| Tensei Oujo to Tensai Reijou no Mahou Kakumei | TBA | 35,604 | 1,073 | ? | No | TBA |
| Tondemo Skill de Isekai Hourou Meshi | TBA | 32,362 | 858 | ? | No | TBA |
| Saikyou Onmyouji no Isekai Tenseiki | TBA | 29,031 | 549 | ? | No | TBA |
| Bungou Stray Dogs 4th Season | TBA | 114,357 | 2,306 | ? | Yes | TBA |
| Koori Zokusei Danshi to Cool na Douryou Joshi | TBA | 50,753 | 844 | ? | No | TBA |
| Isekai Nonbiri Nouka | TBA | 35,804 | 928 | ? | No | TBA |
| Ningen Fushin no Boukensha-tachi ga Sekai wo Sukuu you desu | TBA | 33,520 | 583 | ? | No | TBA |
| Hyouken no Majutsushi ga Sekai wo Suberu | TBA | 24,897 | 607 | ? | No | TBA |
| Itai no wa Iya nano de Bougyoryoku ni Kyokufuri Shitai to Omoimasu. 2 | TBA | 102,975 | 1,102 | ? | Yes | TBA |
| Eiyuu-ou, Bu wo Kiwameru Tame Tenseisu: Soshite, Sekai Saikyou no Minarai Kishi♀ | TBA | 29,178 | 504 | ? | No | TBA |
| Benriya Saitou-san, Isekai ni Iku | TBA | 29,601 | 431 | ? | No | TBA |
| Kaiko sareta Ankoku Heishi (30-dai) no Slow na Second Life | TBA | 24,105 | 368 | ? | No | TBA |
| Oniichan wa Oshimai! | TBA | 31,712 | 1,185 | ? | No | TBA |
| Kubo-san wa Mob wo Yurusanai | TBA | 58,421 | 904 | ? | No | TBA |
| Trigun Stampede | TBA | 49,015 | 989 | ? | No | TBA |
| Spy Kyoushitsu | TBA | 53,543 | 629 | ? | No | TBA |
| Kyokou Suiri Season 2 | TBA | 77,289 | 501 | ? | Yes | TBA |
| Inu ni Nattara Suki na Hito ni Hirowareta. | TBA | 35,310 | 578 | ? | No | TBA |
| Kami-tachi ni Hirowareta Otoko 2nd Season | TBA | 37,599 | 687 | ? | Yes | TBA |
| Rougo ni Sonaete Isekai de 8-manmai no Kinka wo Tamemasu | TBA | 15,438 | 173 | ? | No | TBA |
| Sugar Apple Fairy Tale | TBA | 21,592 | 327 | ? | No | TBA |
| Shin Shinka no Mi: Shiranai Uchi ni Kachigumi Jinsei | TBA | 29,554 | 549 | ? | No | TBA |
| Tsundere Akuyaku Reijou Liselotte to Jikkyou no Endou-kun to Kaisetsu no Kobayashi-san | TBA | 27,194 | 297 | ? | No | TBA |
| High Card | TBA | 31,867 | 311 | ? | No | TBA |
| Revenger | TBA | 22,652 | 217 | ? | No | TBA |
| Ayakashi Triangle | TBA | 23,495 | 222 | ? | No | TBA |
| Mononogatari | TBA | 16,892 | 142 | ? | No | TBA |
| Ars no Kyojuu | TBA | 14,493 | 84 | ? | No | TBA |
| Ooyukiumi no Kaina | TBA | 21,213 | 149 | ? | No | TBA |
| Tsurune: Tsunagari no Issha | TBA | 21,497 | 256 | ? | No | TBA |
| Nokemono-tachi no Yoru | TBA | 11,985 | 96 | ? | No | TBA |
| Hikari no Ou | TBA | 17,973 | 82 | ? | No | TBA |
| The Legend of Heroes: Sen no Kiseki - Northern War | TBA | 13,636 | 112 | ? | No | TBA |
| Kyuuketsuki Sugu Shinu 2 | TBA | 12,290 | 96 | ? | Yes | TBA |
| Mou Ippon! | TBA | 7,505 | 29 | ? | No | TBA |
| Nijiyon Animation | TBA | 3,778 | 40 | ? | No | TBA |
| D4DJ All Mix | TBA | 4,367 | 77 | ? | No | TBA |
| Technoroid: Overmind | TBA | 6,403 | 67 | ? | No | TBA |
| UniteUp! | TBA | 3,082 | 57 | ? | No | TBA |
| Majutsushi Orphen Hagure Tabi: Urbanrama-hen | TBA | 7,916 | 51 | ? | No | TBA |
| Cardfight!! Vanguard: will+Dress Season 2 | TBA | 1,989 | 14 | ? | Yes | TBA |
| Flaglia: Natsuyasumi no Monogatari | TBA | 3,656 | 31 | ? | No | TBA |
| KJ File 2nd Season | TBA | 1,203 | 11 | ? | Yes | TBA |

### Week 2 (0 eligible shows)
_None currently scheduled in this bucket._

### Week 3+ (0 eligible shows)
_None currently scheduled in this bucket._

### TBA (0 eligible shows)
_None currently scheduled in this bucket._

## 5. New & Changed Entries Since Previous Snapshot
_No new shows, removed entries, episode updates, premiere date changes, or eligibility changes since the previous snapshot._

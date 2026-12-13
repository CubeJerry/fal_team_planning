# Summer 2024 FAL (FakeFAL) — Retrospective Season Summary

## Snapshot Overview
- **Season Folder:** `data/summer_2024/` (`retrospective_sheet` | status: `ended`)
- **Source Archive:** [Shared FAL Spreadsheet](https://docs.google.com/spreadsheets/d/1MqgEH8dc84JSXG70Ar9G1gU4m9lCnnq-Ii1V1yRgU1k) | Participants: `73` | Ace Cap: **`60,000`**
- **Latest Snapshot (UTC):** `2024-09-29T22:01:00Z`
- **Longitudinal History Preserved:** `18` total snapshots across `18` UTC day(s) (`2024-06-02T23:00:00Z` → `2024-09-29T22:01:00Z`, span `118.96` days / `2855.0` hours)
- **Tracked Summer 2024 Entries:** `44` total (`41` eligible, `0` borderline/verify, `3` blacklisted, `0` other ineligible)
- **Season Window (UTC):** `2024-06-30T22:00:00Z` → `2024-09-29T22:00:00Z` | Ace Cap = **`60,000`** Watching+Completed.
- **Full Longitudinal Datasets:** [`shows.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/summer_2024/shows.csv) (metadata) | [`history.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/summer_2024/history.csv) (slim append-only snapshots) | [`daily_growth.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/summer_2024/daily_growth.csv) (daily time-series) | [`fal_weekly.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/summer_2024/fal_weekly.csv) (weekly FAL points & discussion). Query arbitrary dates via `python scripts/query_history.py --season summer_2024 --days-ago 5`.

## 1. Leaderboard — FAL Eligible Shows (Ranked by Watching + Completed)

| # | Title (MAL ID) | Watching (W+C) | PTW | Dropped | Favs | Score | Seq? | Eps | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| 1 | [Tsue to Tsurugi no Wistoria](https://myanimelist.net/anime/58059) (`58059`) | 137,332 | 48,936 | 3,901 | 962 | 7.92 | No | 12 | Week 1 |
| 2 | [Shikanoko Nokonoko Koshitantan](https://myanimelist.net/anime/58426) (`58426`) | 125,485 | 59,305 | 17,132 | 1,346 | 7.13 | No | 12 | Week 1 |
| 3 | [Make Heroine ga Oosugiru!](https://myanimelist.net/anime/57524) (`57524`) | 112,709 | 54,801 | 1,966 | 1,626 | 8.37 | No | 12 | Week 2 |
| 4 | [Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made](https://myanimelist.net/anime/57892) (`57892`) | 97,345 | 30,811 | 5,458 | 518 | 6.47 | No | 12 | Week 1 |
| 5 | [Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai](https://myanimelist.net/anime/57058) (`57058`) | 93,283 | 28,331 | 5,196 | 426 | 6.92 | No | 12 | Week 1 |
| 6 | [Isekai Shikkaku](https://myanimelist.net/anime/52367) (`52367`) | 89,696 | 50,899 | 6,665 | 577 | 7.33 | No | 12 | Week 2 |
| 7 | [Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru.](https://myanimelist.net/anime/54913) (`54913`) | 85,746 | 20,650 | 3,145 | 332 | 7.37 | No | 12 | Week 1 |
| 8 | [Gimai Seikatsu](https://myanimelist.net/anime/52481) (`52481`) | 84,320 | 55,831 | 5,521 | 1,089 | 7.41 | No | 12 | Week 1 |
| 9 | [Giji Harem](https://myanimelist.net/anime/54968) (`54968`) | 78,335 | 48,027 | 6,491 | 909 | 7.89 | No | 12 | Week 1 |
| 10 | [Nige Jouzu no Wakagimi](https://myanimelist.net/anime/54724) (`54724`) | 75,701 | 45,251 | 3,521 | 479 | 7.90 | No | 12 | Week 1 |
| 11 | [Maougun Saikyou no Majutsushi wa Ningen datta](https://myanimelist.net/anime/57876) (`57876`) | 68,487 | 27,055 | 7,451 | 340 | 6.42 | No | 12 | Week 1 |
| 12 | [Isekai Suicide Squad](https://myanimelist.net/anime/55848) (`55848`) | 60,050 | 67,382 | 10,033 | 551 | 6.55 | No | 10 | Week 1 |
| 13 | [Naze Boku no Sekai wo Daremo Oboeteinai no ka?](https://myanimelist.net/anime/56062) (`56062`) | 52,056 | 30,987 | 5,635 | 300 | 6.35 | No | 12 | Week 2 |
| 14 | [2.5-jigen no Ririsa](https://myanimelist.net/anime/53802) (`53802`) | 49,093 | 43,261 | 4,224 | 513 | 7.10 | No | 24 | Week 1 |
| 15 | [Shoushimin Series](https://myanimelist.net/anime/57810) (`57810`) | 46,282 | 37,793 | 4,889 | 385 | 7.32 | No | 10 | Week 1 |
| 16 | [Isekai Yururi Kikou: Kosodateshinagara Boukensha Shimasu](https://myanimelist.net/anime/57380) (`57380`) | 41,106 | 15,486 | 3,916 | 228 | 6.68 | No | 12 | Week 1 |
| 17 | [Katsute Mahou Shoujo to Aku wa Tekitai shiteita.](https://myanimelist.net/anime/57217) (`57217`) | 38,024 | 28,782 | 2,338 | 301 | 7.62 | No | 12 | Week 2 |
| 18 | [Mob kara Hajimaru Tansaku Eiyuutan](https://myanimelist.net/anime/57646) (`57646`) | 37,344 | 15,381 | 4,862 | 127 | 5.84 | No | 12 | Week 1 |
| 19 | [NieR:Automata Ver1.1a Part 2](https://myanimelist.net/anime/56063) (`56063`) | 32,382 | 43,333 | 703 | 291 | 8.02 | Yes | 12 | Week 1 |
| 20 | [Madougushi Dahliya wa Utsumukanai](https://myanimelist.net/anime/56449) (`56449`) | 32,321 | 19,278 | 3,029 | 136 | 6.82 | No | 12 | Week 1 |
| 21 | [Megami no Café Terrace 2nd Season](https://myanimelist.net/anime/55749) (`55749`) | 32,036 | 25,192 | 912 | 318 | 7.36 | Yes | 12 | Week 1 |
| 22 | [Senpai wa Otokonoko](https://myanimelist.net/anime/54855) (`54855`) | 30,493 | 27,764 | 4,510 | 315 | 7.34 | No | 12 | Week 1 |
| 23 | [VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta](https://myanimelist.net/anime/54284) (`54284`) | 29,365 | 19,776 | 4,686 | 162 | 7.14 | No | 12 | Week 1 |
| 24 | [Koi wa Futago de Warikirenai](https://myanimelist.net/anime/55996) (`55996`) | 26,146 | 21,918 | 3,236 | 192 | 6.35 | No | 12 | Week 2 |
| 25 | [Boku no Tsuma wa Kanjou ga Nai](https://myanimelist.net/anime/58272) (`58272`) | 25,949 | 17,351 | 4,700 | 188 | 6.82 | No | 12 | Week 1 |
| 26 | [Bye Bye, Earth](https://myanimelist.net/anime/53626) (`53626`) | 24,806 | 18,936 | 4,853 | 104 | 6.14 | No | 20 | Week 2 |
| 27 | [Atri: My Dear Moments](https://myanimelist.net/anime/53128) (`53128`) | 24,486 | 32,928 | 3,062 | 281 | 7.16 | No | 13 | Week 2 |
| 28 | [Kimi to Boku no Saigo no Senjou, Aruiwa Sekai ga Hajimaru Seisen Season II](https://myanimelist.net/anime/49981) (`49981`) | 22,528 | 54,661 | 1,913 | 470 | 6.77 | Yes | 12 | Week 2 |
| 29 | [Mayonaka Punch](https://myanimelist.net/anime/57947) (`57947`) | 20,735 | 17,400 | 2,246 | 152 | 7.37 | No | 12 | Week 2 |
| 30 | [Kono Sekai wa Fukanzen Sugiru](https://myanimelist.net/anime/54835) (`54835`) | 20,449 | 12,849 | 4,066 | 49 | 6.53 | No | 13 | Week 1 |
| 31 | [Tasogare Out Focus](https://myanimelist.net/anime/55844) (`55844`) | 19,434 | 18,028 | 1,849 | 332 | 7.53 | No | 12 | Week 1 |
| 32 | [Elf-san wa Yaserarenai.](https://myanimelist.net/anime/57845) (`57845`) | 18,910 | 14,891 | 3,933 | 150 | 5.61 | No | 12 | Week 1 |
| 33 | [Dungeon no Naka no Hito](https://myanimelist.net/anime/56348) (`56348`) | 18,156 | 12,557 | 2,123 | 61 | 7.05 | No | 12 | Week 1 |
| 34 | [Shy 2nd Season](https://myanimelist.net/anime/57567) (`57567`) | 11,648 | 11,357 | 709 | 61 | 6.91 | Yes | 12 | Week 1 |
| 35 | [Na Nare Hana Nare](https://myanimelist.net/anime/57099) (`57099`) | 11,588 | 12,435 | 2,957 | 64 | 6.43 | No | 12 | Week 1 |
| 36 | [Tasuuketsu](https://myanimelist.net/anime/57945) (`57945`) | 8,370 | 6,057 | 3,935 | 31 | 4.76 | No | ? | Week 1 |
| 37 | [Sengoku Youko: Senma Konton-hen](https://myanimelist.net/anime/58488) (`58488`) | 7,900 | 9,160 | 386 | 43 | 7.20 | No | 22 | Week 3+ |
| 38 | [Tensui no Sakuna-hime](https://myanimelist.net/anime/58357) (`58357`) | 7,853 | 5,828 | 1,734 | 26 | 6.71 | No | 13 | Week 1 |
| 39 | [Ramen Akaneko](https://myanimelist.net/anime/57325) (`57325`) | 6,203 | 4,391 | 972 | 52 | 7.34 | No | 12 | Week 1 |
| 40 | [Grendizer U](https://myanimelist.net/anime/56189) (`56189`) | 2,346 | 3,717 | 693 | 31 | 6.03 | No | 13 | Week 1 |
| 41 | [Kinnikuman: Kanpeki Chоujin Shiso-hen](https://myanimelist.net/anime/54730) (`54730`) | 2,028 | 4,290 | 407 | 26 | 6.86 | No | 11 | Week 2 |

### Explicitly Blacklisted Summer 2024 Shows (Ineligible per FAL Rules)
- **Tokidoki Bosotto Russia-go de Dereru Tonari no Alya-san** (`54744`) — Watching: `219,604`, Members: `315,431`, Favs: `4,115`, Aired: `2024-07-03`
- **Kami no Tou: Ouji no Kikan** (`52635`) — Watching: `115,143`, Members: `211,246`, Favs: `1,116`, Aired: `2024-07-07`
- **Fairy Tail: 100-nen Quest** (`49785`) — Watching: `49,656`, Members: `134,813`, Favs: `1,522`, Aired: `2024-07-07`

## 2. Growth Velocity Tables (Eligible Shows)
_Legend: 🔥 = annualized weekly pace >= 5,000 PTW/wk (breakout trigger); ⭐ = >= 2,000 PTW/wk (watchlist trigger)._

### 24-Hour Growth
_Insufficient history for 24-hour growth (need snapshot >= 12h old; current span: 2855.0h across 18 snapshot(s))._

### 3-Day Growth
_Insufficient history for 3-day growth (need snapshot >= 48h old; current span: 2855.0h across 18 snapshot(s))._

### 7-Day Growth (vs. `2024-09-22T22:01:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 54,801 | +1,134 | +2.11% | +1,134 | No | Week 2 |
| 2 | Nige Jouzu no Wakagimi | 45,251 | +1,084 | +2.45% | +1,084 | No | Week 1 |
| 3 | Atri: My Dear Moments | 32,928 | +528 | +1.63% | +528 | No | Week 2 |
| 4 | 2.5-jigen no Ririsa | 43,261 | +499 | +1.17% | +499 | No | Week 1 |
| 5 | Shoushimin Series | 37,793 | +354 | +0.95% | +354 | No | Week 1 |
| 6 | Mayonaka Punch | 17,400 | +284 | +1.66% | +284 | No | Week 2 |
| 7 | Giji Harem | 48,027 | +258 | +0.54% | +258 | No | Week 1 |
| 8 | Tsue to Tsurugi no Wistoria | 48,936 | +204 | +0.42% | +204 | No | Week 1 |
| 9 | Senpai wa Otokonoko | 27,764 | +89 | +0.32% | +89 | No | Week 1 |
| 10 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 19,776 | +88 | +0.45% | +88 | No | Week 1 |
| 11 | Kimi to Boku no Saigo no Senjou, Aruiwa Sekai ga Hajimaru Seisen Season II | 54,661 | +84 | +0.15% | +84 | Yes | Week 2 |
| 12 | Tasuuketsu | 6,057 | +81 | +1.36% | +81 | No | Week 1 |
| 13 | Sengoku Youko: Senma Konton-hen | 9,160 | +73 | +0.80% | +73 | No | Week 3+ |
| 14 | Na Nare Hana Nare | 12,435 | +70 | +0.57% | +70 | No | Week 1 |
| 15 | Ramen Akaneko | 4,391 | +65 | +1.50% | +65 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Nige Jouzu no Wakagimi | 44,167 | 45,251 | +1,084 | +2.45% | No | Week 1 |
| 2 | Make Heroine ga Oosugiru! | 53,667 | 54,801 | +1,134 | +2.11% | No | Week 2 |
| 3 | Mayonaka Punch | 17,116 | 17,400 | +284 | +1.66% | No | Week 2 |
| 4 | Atri: My Dear Moments | 32,400 | 32,928 | +528 | +1.63% | No | Week 2 |
| 5 | Ramen Akaneko | 4,326 | 4,391 | +65 | +1.50% | No | Week 1 |
| 6 | Tasuuketsu | 5,976 | 6,057 | +81 | +1.36% | No | Week 1 |
| 7 | 2.5-jigen no Ririsa | 42,762 | 43,261 | +499 | +1.17% | No | Week 1 |
| 8 | Tensui no Sakuna-hime | 5,772 | 5,828 | +56 | +0.97% | No | Week 1 |
| 9 | Shoushimin Series | 37,439 | 37,793 | +354 | +0.95% | No | Week 1 |
| 10 | Sengoku Youko: Senma Konton-hen | 9,087 | 9,160 | +73 | +0.80% | No | Week 3+ |
| 11 | Na Nare Hana Nare | 12,365 | 12,435 | +70 | +0.57% | No | Week 1 |
| 12 | Giji Harem | 47,769 | 48,027 | +258 | +0.54% | No | Week 1 |
| 13 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 19,688 | 19,776 | +88 | +0.45% | No | Week 1 |
| 14 | Grendizer U | 3,701 | 3,717 | +16 | +0.43% | No | Week 1 |
| 15 | Tsue to Tsurugi no Wistoria | 48,732 | 48,936 | +204 | +0.42% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 1,626 | +362 | +28.64% | 54,801 | No | Week 2 |
| 2 | Tsue to Tsurugi no Wistoria | 962 | +143 | +17.46% | 48,936 | No | Week 1 |
| 3 | Giji Harem | 909 | +103 | +12.78% | 48,027 | No | Week 1 |
| 4 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 332 | +78 | +30.71% | 20,650 | No | Week 1 |
| 5 | Isekai Shikkaku | 577 | +66 | +12.92% | 50,899 | No | Week 2 |
| 6 | NieR:Automata Ver1.1a Part 2 | 291 | +57 | +24.36% | 43,333 | Yes | Week 1 |
| 7 | Gimai Seikatsu | 1,089 | +53 | +5.12% | 55,831 | No | Week 1 |
| 8 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 518 | +51 | +10.92% | 30,811 | No | Week 1 |
| 9 | Mayonaka Punch | 152 | +42 | +38.18% | 17,400 | No | Week 2 |
| 10 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 301 | +41 | +15.77% | 28,782 | No | Week 2 |
| 11 | Shikanoko Nokonoko Koshitantan | 1,346 | +36 | +2.75% | 59,305 | No | Week 1 |
| 12 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 426 | +36 | +9.23% | 28,331 | No | Week 1 |
| 13 | Nige Jouzu no Wakagimi | 479 | +34 | +7.64% | 45,251 | No | Week 1 |
| 14 | Senpai wa Otokonoko | 315 | +31 | +10.92% | 27,764 | No | Week 1 |
| 15 | 2.5-jigen no Ririsa | 513 | +25 | +5.12% | 43,261 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Mayonaka Punch | 110 | 152 | +42 | +38.18% | No | Week 2 |
| 2 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 254 | 332 | +78 | +30.71% | No | Week 1 |
| 3 | Make Heroine ga Oosugiru! | 1,264 | 1,626 | +362 | +28.64% | No | Week 2 |
| 4 | NieR:Automata Ver1.1a Part 2 | 234 | 291 | +57 | +24.36% | Yes | Week 1 |
| 5 | Tsue to Tsurugi no Wistoria | 819 | 962 | +143 | +17.46% | No | Week 1 |
| 6 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 260 | 301 | +41 | +15.77% | No | Week 2 |
| 7 | Kono Sekai wa Fukanzen Sugiru | 43 | 49 | +6 | +13.95% | No | Week 1 |
| 8 | Isekai Shikkaku | 511 | 577 | +66 | +12.92% | No | Week 2 |
| 9 | Giji Harem | 806 | 909 | +103 | +12.78% | No | Week 1 |
| 10 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 467 | 518 | +51 | +10.92% | No | Week 1 |
| 11 | Senpai wa Otokonoko | 284 | 315 | +31 | +10.92% | No | Week 1 |
| 12 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 147 | 162 | +15 | +10.20% | No | Week 1 |
| 13 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 390 | 426 | +36 | +9.23% | No | Week 1 |
| 14 | Kinnikuman: Kanpeki Chоujin Shiso-hen | 24 | 26 | +2 | +8.33% | No | Week 2 |
| 15 | Tensui no Sakuna-hime | 24 | 26 | +2 | +8.33% | No | Week 1 |

### 14-Day Growth (vs. `2024-09-15T22:01:00Z`, Δ `336.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 54,801 | +3,285 | +6.38% | +1,642 | No | Week 2 |
| 2 | Nige Jouzu no Wakagimi | 45,251 | +2,608 | +6.12% | +1,304 | No | Week 1 |
| 3 | Tsue to Tsurugi no Wistoria | 48,936 | +1,284 | +2.69% | +642 | No | Week 1 |
| 4 | 2.5-jigen no Ririsa | 43,261 | +1,140 | +2.71% | +570 | No | Week 1 |
| 5 | Atri: My Dear Moments | 32,928 | +929 | +2.90% | +464 | No | Week 2 |
| 6 | Shoushimin Series | 37,793 | +728 | +1.96% | +364 | No | Week 1 |
| 7 | Mayonaka Punch | 17,400 | +645 | +3.85% | +322 | No | Week 2 |
| 8 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 28,782 | +642 | +2.28% | +321 | No | Week 2 |
| 9 | Giji Harem | 48,027 | +549 | +1.16% | +274 | No | Week 1 |
| 10 | NieR:Automata Ver1.1a Part 2 | 43,333 | +365 | +0.85% | +182 | Yes | Week 1 |
| 11 | Senpai wa Otokonoko | 27,764 | +342 | +1.25% | +171 | No | Week 1 |
| 12 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 19,776 | +306 | +1.57% | +153 | No | Week 1 |
| 13 | Dungeon no Naka no Hito | 12,557 | +269 | +2.19% | +134 | No | Week 1 |
| 14 | Koi wa Futago de Warikirenai | 21,918 | +261 | +1.21% | +130 | No | Week 2 |
| 15 | Kimi to Boku no Saigo no Senjou, Aruiwa Sekai ga Hajimaru Seisen Season II | 54,661 | +203 | +0.37% | +102 | Yes | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 51,516 | 54,801 | +3,285 | +6.38% | No | Week 2 |
| 2 | Nige Jouzu no Wakagimi | 42,643 | 45,251 | +2,608 | +6.12% | No | Week 1 |
| 3 | Mayonaka Punch | 16,755 | 17,400 | +645 | +3.85% | No | Week 2 |
| 4 | Ramen Akaneko | 4,255 | 4,391 | +136 | +3.20% | No | Week 1 |
| 5 | Tasuuketsu | 5,877 | 6,057 | +180 | +3.06% | No | Week 1 |
| 6 | Atri: My Dear Moments | 31,999 | 32,928 | +929 | +2.90% | No | Week 2 |
| 7 | 2.5-jigen no Ririsa | 42,121 | 43,261 | +1,140 | +2.71% | No | Week 1 |
| 8 | Tsue to Tsurugi no Wistoria | 47,652 | 48,936 | +1,284 | +2.69% | No | Week 1 |
| 9 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 28,140 | 28,782 | +642 | +2.28% | No | Week 2 |
| 10 | Dungeon no Naka no Hito | 12,288 | 12,557 | +269 | +2.19% | No | Week 1 |
| 11 | Tensui no Sakuna-hime | 5,710 | 5,828 | +118 | +2.07% | No | Week 1 |
| 12 | Shoushimin Series | 37,065 | 37,793 | +728 | +1.96% | No | Week 1 |
| 13 | Sengoku Youko: Senma Konton-hen | 9,014 | 9,160 | +146 | +1.62% | No | Week 3+ |
| 14 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 19,470 | 19,776 | +306 | +1.57% | No | Week 1 |
| 15 | Na Nare Hana Nare | 12,261 | 12,435 | +174 | +1.42% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 1,626 | +506 | +45.18% | 54,801 | No | Week 2 |
| 2 | Giji Harem | 909 | +245 | +36.90% | 48,027 | No | Week 1 |
| 3 | Tsue to Tsurugi no Wistoria | 962 | +206 | +27.25% | 48,936 | No | Week 1 |
| 4 | Gimai Seikatsu | 1,089 | +169 | +18.37% | 55,831 | No | Week 1 |
| 5 | Shikanoko Nokonoko Koshitantan | 1,346 | +95 | +7.59% | 59,305 | No | Week 1 |
| 6 | Isekai Shikkaku | 577 | +95 | +19.71% | 50,899 | No | Week 2 |
| 7 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 332 | +95 | +40.08% | 20,650 | No | Week 1 |
| 8 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 426 | +92 | +27.54% | 28,331 | No | Week 1 |
| 9 | NieR:Automata Ver1.1a Part 2 | 291 | +69 | +31.08% | 43,333 | Yes | Week 1 |
| 10 | Nige Jouzu no Wakagimi | 479 | +64 | +15.42% | 45,251 | No | Week 1 |
| 11 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 518 | +55 | +11.88% | 30,811 | No | Week 1 |
| 12 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 301 | +54 | +21.86% | 28,782 | No | Week 2 |
| 13 | Mayonaka Punch | 152 | +50 | +49.02% | 17,400 | No | Week 2 |
| 14 | Shoushimin Series | 385 | +38 | +10.95% | 37,793 | No | Week 1 |
| 15 | Senpai wa Otokonoko | 315 | +38 | +13.72% | 27,764 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Mayonaka Punch | 102 | 152 | +50 | +49.02% | No | Week 2 |
| 2 | Make Heroine ga Oosugiru! | 1,120 | 1,626 | +506 | +45.18% | No | Week 2 |
| 3 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 237 | 332 | +95 | +40.08% | No | Week 1 |
| 4 | Giji Harem | 664 | 909 | +245 | +36.90% | No | Week 1 |
| 5 | NieR:Automata Ver1.1a Part 2 | 222 | 291 | +69 | +31.08% | Yes | Week 1 |
| 6 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 334 | 426 | +92 | +27.54% | No | Week 1 |
| 7 | Tsue to Tsurugi no Wistoria | 756 | 962 | +206 | +27.25% | No | Week 1 |
| 8 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 247 | 301 | +54 | +21.86% | No | Week 2 |
| 9 | Ramen Akaneko | 43 | 52 | +9 | +20.93% | No | Week 1 |
| 10 | Isekai Shikkaku | 482 | 577 | +95 | +19.71% | No | Week 2 |
| 11 | Gimai Seikatsu | 920 | 1,089 | +169 | +18.37% | No | Week 1 |
| 12 | Sengoku Youko: Senma Konton-hen | 37 | 43 | +6 | +16.22% | No | Week 3+ |
| 13 | Nige Jouzu no Wakagimi | 415 | 479 | +64 | +15.42% | No | Week 1 |
| 14 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 142 | 162 | +20 | +14.08% | No | Week 1 |
| 15 | Kono Sekai wa Fukanzen Sugiru | 43 | 49 | +6 | +13.95% | No | Week 1 |

### Cumulative Growth Since First Snapshot (119.0 days) (vs. `2024-06-02T23:00:00Z`, Δ `2855.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! ⭐ | 54,801 | +41,683 | +317.75% | +2,453 | No | Week 2 |
| 2 | Shikanoko Nokonoko Koshitantan ⭐ | 59,305 | +41,263 | +228.71% | +2,428 | No | Week 1 |
| 3 | Nige Jouzu no Wakagimi ⭐ | 45,251 | +35,253 | +352.60% | +2,074 | No | Week 1 |
| 4 | Tsue to Tsurugi no Wistoria ⭐ | 48,936 | +34,708 | +243.94% | +2,042 | No | Week 1 |
| 5 | Giji Harem | 48,027 | +25,685 | +114.96% | +1,511 | No | Week 1 |
| 6 | Isekai Shikkaku | 50,899 | +23,544 | +86.07% | +1,385 | No | Week 2 |
| 7 | Shoushimin Series | 37,793 | +22,672 | +149.94% | +1,334 | No | Week 1 |
| 8 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 28,331 | +20,431 | +258.62% | +1,202 | No | Week 1 |
| 9 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 30,811 | +17,597 | +133.17% | +1,035 | No | Week 1 |
| 10 | Naze Boku no Sekai wo Daremo Oboeteinai no ka? | 30,987 | +16,004 | +106.81% | +942 | No | Week 2 |
| 11 | 2.5-jigen no Ririsa | 43,261 | +15,905 | +58.14% | +936 | No | Week 1 |
| 12 | Isekai Suicide Squad | 67,382 | +15,696 | +30.37% | +924 | No | Week 1 |
| 13 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 28,782 | +14,932 | +107.81% | +879 | No | Week 2 |
| 14 | Maougun Saikyou no Majutsushi wa Ningen datta | 27,055 | +13,756 | +103.44% | +809 | No | Week 1 |
| 15 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 20,650 | +13,727 | +198.28% | +808 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Tasuuketsu | 1,054 | 6,057 | +5,003 | +474.67% | No | Week 1 |
| 2 | Nige Jouzu no Wakagimi | 9,998 | 45,251 | +35,253 | +352.60% | No | Week 1 |
| 3 | Make Heroine ga Oosugiru! | 13,118 | 54,801 | +41,683 | +317.75% | No | Week 2 |
| 4 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 7,900 | 28,331 | +20,431 | +258.62% | No | Week 1 |
| 5 | Tsue to Tsurugi no Wistoria | 14,228 | 48,936 | +34,708 | +243.94% | No | Week 1 |
| 6 | Shikanoko Nokonoko Koshitantan | 18,042 | 59,305 | +41,263 | +228.71% | No | Week 1 |
| 7 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 6,923 | 20,650 | +13,727 | +198.28% | No | Week 1 |
| 8 | Tensui no Sakuna-hime | 2,035 | 5,828 | +3,793 | +186.39% | No | Week 1 |
| 9 | Mayonaka Punch | 6,328 | 17,400 | +11,072 | +174.97% | No | Week 2 |
| 10 | Shoushimin Series | 15,121 | 37,793 | +22,672 | +149.94% | No | Week 1 |
| 11 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 13,214 | 30,811 | +17,597 | +133.17% | No | Week 1 |
| 12 | Bye Bye, Earth | 8,501 | 18,936 | +10,435 | +122.75% | No | Week 2 |
| 13 | Giji Harem | 22,342 | 48,027 | +25,685 | +114.96% | No | Week 1 |
| 14 | Dungeon no Naka no Hito | 5,943 | 12,557 | +6,614 | +111.29% | No | Week 1 |
| 15 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 9,475 | 19,776 | +10,301 | +108.72% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 1,626 | +1,575 | +3088.24% | 54,801 | No | Week 2 |
| 2 | Shikanoko Nokonoko Koshitantan | 1,346 | +1,274 | +1769.44% | 59,305 | No | Week 1 |
| 3 | Tsue to Tsurugi no Wistoria | 962 | +917 | +2037.78% | 48,936 | No | Week 1 |
| 4 | Giji Harem | 909 | +772 | +563.50% | 48,027 | No | Week 1 |
| 5 | Gimai Seikatsu | 1,089 | +675 | +163.04% | 55,831 | No | Week 1 |
| 6 | Nige Jouzu no Wakagimi | 479 | +469 | +4690.00% | 45,251 | No | Week 1 |
| 7 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 518 | +440 | +564.10% | 30,811 | No | Week 1 |
| 8 | Isekai Shikkaku | 577 | +436 | +309.22% | 50,899 | No | Week 2 |
| 9 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 426 | +401 | +1604.00% | 28,331 | No | Week 1 |
| 10 | Shoushimin Series | 385 | +351 | +1032.35% | 37,793 | No | Week 1 |
| 11 | 2.5-jigen no Ririsa | 513 | +328 | +177.30% | 43,261 | No | Week 1 |
| 12 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 332 | +317 | +2113.33% | 20,650 | No | Week 1 |
| 13 | Isekai Suicide Squad | 551 | +305 | +123.98% | 67,382 | No | Week 1 |
| 14 | Maougun Saikyou no Majutsushi wa Ningen datta | 340 | +279 | +457.38% | 27,055 | No | Week 1 |
| 15 | Tasogare Out Focus | 332 | +262 | +374.29% | 18,028 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 51 | 1,626 | +1,575 | +3088.24% | No | Week 2 |
| 2 | Tsue to Tsurugi no Wistoria | 45 | 962 | +917 | +2037.78% | No | Week 1 |
| 3 | Shikanoko Nokonoko Koshitantan | 72 | 1,346 | +1,274 | +1769.44% | No | Week 1 |
| 4 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 25 | 426 | +401 | +1604.00% | No | Week 1 |
| 5 | Shoushimin Series | 34 | 385 | +351 | +1032.35% | No | Week 1 |
| 6 | Boku no Tsuma wa Kanjou ga Nai | 27 | 188 | +161 | +596.30% | No | Week 1 |
| 7 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 44 | 301 | +257 | +584.09% | No | Week 2 |
| 8 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 78 | 518 | +440 | +564.10% | No | Week 1 |
| 9 | Giji Harem | 137 | 909 | +772 | +563.50% | No | Week 1 |
| 10 | Maougun Saikyou no Majutsushi wa Ningen datta | 61 | 340 | +279 | +457.38% | No | Week 1 |
| 11 | Naze Boku no Sekai wo Daremo Oboeteinai no ka? | 55 | 300 | +245 | +445.45% | No | Week 2 |
| 12 | Senpai wa Otokonoko | 58 | 315 | +257 | +443.10% | No | Week 1 |
| 13 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 31 | 162 | +131 | +422.58% | No | Week 1 |
| 14 | Isekai Yururi Kikou: Kosodateshinagara Boukensha Shimasu | 44 | 228 | +184 | +418.18% | No | Week 1 |
| 15 | Tasogare Out Focus | 70 | 332 | +262 | +374.29% | No | Week 1 |

### Since Prior Snapshot (168.0h) (vs. `2024-09-22T22:01:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 54,801 | +1,134 | +2.11% | +1,134 | No | Week 2 |
| 2 | Nige Jouzu no Wakagimi | 45,251 | +1,084 | +2.45% | +1,084 | No | Week 1 |
| 3 | Atri: My Dear Moments | 32,928 | +528 | +1.63% | +528 | No | Week 2 |
| 4 | 2.5-jigen no Ririsa | 43,261 | +499 | +1.17% | +499 | No | Week 1 |
| 5 | Shoushimin Series | 37,793 | +354 | +0.95% | +354 | No | Week 1 |
| 6 | Mayonaka Punch | 17,400 | +284 | +1.66% | +284 | No | Week 2 |
| 7 | Giji Harem | 48,027 | +258 | +0.54% | +258 | No | Week 1 |
| 8 | Tsue to Tsurugi no Wistoria | 48,936 | +204 | +0.42% | +204 | No | Week 1 |
| 9 | Senpai wa Otokonoko | 27,764 | +89 | +0.32% | +89 | No | Week 1 |
| 10 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 19,776 | +88 | +0.45% | +88 | No | Week 1 |
| 11 | Kimi to Boku no Saigo no Senjou, Aruiwa Sekai ga Hajimaru Seisen Season II | 54,661 | +84 | +0.15% | +84 | Yes | Week 2 |
| 12 | Tasuuketsu | 6,057 | +81 | +1.36% | +81 | No | Week 1 |
| 13 | Sengoku Youko: Senma Konton-hen | 9,160 | +73 | +0.80% | +73 | No | Week 3+ |
| 14 | Na Nare Hana Nare | 12,435 | +70 | +0.57% | +70 | No | Week 1 |
| 15 | Ramen Akaneko | 4,391 | +65 | +1.50% | +65 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Nige Jouzu no Wakagimi | 44,167 | 45,251 | +1,084 | +2.45% | No | Week 1 |
| 2 | Make Heroine ga Oosugiru! | 53,667 | 54,801 | +1,134 | +2.11% | No | Week 2 |
| 3 | Mayonaka Punch | 17,116 | 17,400 | +284 | +1.66% | No | Week 2 |
| 4 | Atri: My Dear Moments | 32,400 | 32,928 | +528 | +1.63% | No | Week 2 |
| 5 | Ramen Akaneko | 4,326 | 4,391 | +65 | +1.50% | No | Week 1 |
| 6 | Tasuuketsu | 5,976 | 6,057 | +81 | +1.36% | No | Week 1 |
| 7 | 2.5-jigen no Ririsa | 42,762 | 43,261 | +499 | +1.17% | No | Week 1 |
| 8 | Tensui no Sakuna-hime | 5,772 | 5,828 | +56 | +0.97% | No | Week 1 |
| 9 | Shoushimin Series | 37,439 | 37,793 | +354 | +0.95% | No | Week 1 |
| 10 | Sengoku Youko: Senma Konton-hen | 9,087 | 9,160 | +73 | +0.80% | No | Week 3+ |
| 11 | Na Nare Hana Nare | 12,365 | 12,435 | +70 | +0.57% | No | Week 1 |
| 12 | Giji Harem | 47,769 | 48,027 | +258 | +0.54% | No | Week 1 |
| 13 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 19,688 | 19,776 | +88 | +0.45% | No | Week 1 |
| 14 | Grendizer U | 3,701 | 3,717 | +16 | +0.43% | No | Week 1 |
| 15 | Tsue to Tsurugi no Wistoria | 48,732 | 48,936 | +204 | +0.42% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Make Heroine ga Oosugiru! | 1,626 | +362 | +28.64% | 54,801 | No | Week 2 |
| 2 | Tsue to Tsurugi no Wistoria | 962 | +143 | +17.46% | 48,936 | No | Week 1 |
| 3 | Giji Harem | 909 | +103 | +12.78% | 48,027 | No | Week 1 |
| 4 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 332 | +78 | +30.71% | 20,650 | No | Week 1 |
| 5 | Isekai Shikkaku | 577 | +66 | +12.92% | 50,899 | No | Week 2 |
| 6 | NieR:Automata Ver1.1a Part 2 | 291 | +57 | +24.36% | 43,333 | Yes | Week 1 |
| 7 | Gimai Seikatsu | 1,089 | +53 | +5.12% | 55,831 | No | Week 1 |
| 8 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 518 | +51 | +10.92% | 30,811 | No | Week 1 |
| 9 | Mayonaka Punch | 152 | +42 | +38.18% | 17,400 | No | Week 2 |
| 10 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 301 | +41 | +15.77% | 28,782 | No | Week 2 |
| 11 | Shikanoko Nokonoko Koshitantan | 1,346 | +36 | +2.75% | 59,305 | No | Week 1 |
| 12 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 426 | +36 | +9.23% | 28,331 | No | Week 1 |
| 13 | Nige Jouzu no Wakagimi | 479 | +34 | +7.64% | 45,251 | No | Week 1 |
| 14 | Senpai wa Otokonoko | 315 | +31 | +10.92% | 27,764 | No | Week 1 |
| 15 | 2.5-jigen no Ririsa | 513 | +25 | +5.12% | 43,261 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Mayonaka Punch | 110 | 152 | +42 | +38.18% | No | Week 2 |
| 2 | Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 254 | 332 | +78 | +30.71% | No | Week 1 |
| 3 | Make Heroine ga Oosugiru! | 1,264 | 1,626 | +362 | +28.64% | No | Week 2 |
| 4 | NieR:Automata Ver1.1a Part 2 | 234 | 291 | +57 | +24.36% | Yes | Week 1 |
| 5 | Tsue to Tsurugi no Wistoria | 819 | 962 | +143 | +17.46% | No | Week 1 |
| 6 | Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 260 | 301 | +41 | +15.77% | No | Week 2 |
| 7 | Kono Sekai wa Fukanzen Sugiru | 43 | 49 | +6 | +13.95% | No | Week 1 |
| 8 | Isekai Shikkaku | 511 | 577 | +66 | +12.92% | No | Week 2 |
| 9 | Giji Harem | 806 | 909 | +103 | +12.78% | No | Week 1 |
| 10 | Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 467 | 518 | +51 | +10.92% | No | Week 1 |
| 11 | Senpai wa Otokonoko | 284 | 315 | +31 | +10.92% | No | Week 1 |
| 12 | VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 147 | 162 | +15 | +10.20% | No | Week 1 |
| 13 | Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 390 | 426 | +36 | +9.23% | No | Week 1 |
| 14 | Kinnikuman: Kanpeki Chоujin Shiso-hen | 24 | 26 | +2 | +8.33% | No | Week 2 |
| 15 | Tensui no Sakuna-hime | 24 | 26 | +2 | +8.33% | No | Week 1 |

## 3. Premiere Week Breakdown (Eligible Shows)
_Boundaries: **Week 1** `<= 2024-07-14`, **Week 2** `<= 2024-07-21`, **Week 3+** `> 2024-07-21` (after `2024-08-11` = Week 5 DQ risk), **TBA** = exact day unconfirmed._

### Week 1 (30 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Tsue to Tsurugi no Wistoria | 2024-07-07 | 48,936 | 962 | 12 | No | TBA |
| Shikanoko Nokonoko Koshitantan | 2024-07-07 | 59,305 | 1,346 | 12 | No | TBA |
| Hazurewaku no "Joutai Ijou Skill" de Saikyou ni Natta Ore ga Subete wo Juurin suru made | 2024-07-04 | 30,811 | 518 | 12 | No | TBA |
| Ore wa Subete wo "Parry" suru: Gyaku Kanchigai no Sekai Saikyou wa Boukensha ni Naritai | 2024-07-04 | 28,331 | 426 | 12 | No | TBA |
| Shinmai Ossan Boukensha, Saikyou Party ni Shinu hodo Kitaerarete Muteki ni Naru. | 2024-07-01 | 20,650 | 332 | 12 | No | TBA |
| Gimai Seikatsu | 2024-07-04 | 55,831 | 1,089 | 12 | No | TBA |
| Giji Harem | 2024-07-04 | 48,027 | 909 | 12 | No | TBA |
| Nige Jouzu no Wakagimi | 2024-07-06 | 45,251 | 479 | 12 | No | TBA |
| Maougun Saikyou no Majutsushi wa Ningen datta | 2024-06-26 | 27,055 | 340 | 12 | No | TBA |
| Isekai Suicide Squad | 2024-06-27 | 67,382 | 551 | 10 | No | TBA |
| 2.5-jigen no Ririsa | 2024-07-05 | 43,261 | 513 | 24 | No | TBA |
| Shoushimin Series | 2024-07-06 | 37,793 | 385 | 10 | No | TBA |
| Isekai Yururi Kikou: Kosodateshinagara Boukensha Shimasu | 2024-07-07 | 15,486 | 228 | 12 | No | TBA |
| Mob kara Hajimaru Tansaku Eiyuutan | 2024-07-06 | 15,381 | 127 | 12 | No | TBA |
| NieR:Automata Ver1.1a Part 2 | 2024-07-05 | 43,333 | 291 | 12 | Yes | TBA |
| Madougushi Dahliya wa Utsumukanai | 2024-07-06 | 19,278 | 136 | 12 | No | TBA |
| Megami no Café Terrace 2nd Season | 2024-07-04 | 25,192 | 318 | 12 | Yes | TBA |
| Senpai wa Otokonoko | 2024-07-04 | 27,764 | 315 | 12 | No | TBA |
| VTuber Nandaga Haishin Kiri Wasuretara Densetsu ni Natteta | 2024-07-07 | 19,776 | 162 | 12 | No | TBA |
| Boku no Tsuma wa Kanjou ga Nai | 2024-06-29 | 17,351 | 188 | 12 | No | TBA |
| Kono Sekai wa Fukanzen Sugiru | 2024-07-05 | 12,849 | 49 | 13 | No | TBA |
| Tasogare Out Focus | 2024-07-04 | 18,028 | 332 | 12 | No | TBA |
| Elf-san wa Yaserarenai. | 2024-07-06 | 14,891 | 150 | 12 | No | TBA |
| Dungeon no Naka no Hito | 2024-07-05 | 12,557 | 61 | 12 | No | TBA |
| Shy 2nd Season | 2024-07-01 | 11,357 | 61 | 12 | Yes | TBA |
| Na Nare Hana Nare | 2024-07-07 | 12,435 | 64 | 12 | No | TBA |
| Tasuuketsu | 2024-07-02 | 6,057 | 31 | ? | No | TBA |
| Tensui no Sakuna-hime | 2024-07-06 | 5,828 | 26 | 13 | No | TBA |
| Ramen Akaneko | 2024-07-04 | 4,391 | 52 | 12 | No | TBA |
| Grendizer U | 2024-07-05 | 3,717 | 31 | 13 | No | TBA |

### Week 2 (10 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Make Heroine ga Oosugiru! | 2024-07-13 | 54,801 | 1,626 | 12 | No | TBA |
| Isekai Shikkaku | 2024-07-09 | 50,899 | 577 | 12 | No | TBA |
| Naze Boku no Sekai wo Daremo Oboeteinai no ka? | 2024-07-13 | 30,987 | 300 | 12 | No | TBA |
| Katsute Mahou Shoujo to Aku wa Tekitai shiteita. | 2024-07-09 | 28,782 | 301 | 12 | No | TBA |
| Koi wa Futago de Warikirenai | 2024-07-10 | 21,918 | 192 | 12 | No | TBA |
| Bye Bye, Earth | 2024-07-12 | 18,936 | 104 | 20 | No | TBA |
| Atri: My Dear Moments | 2024-07-13 | 32,928 | 281 | 13 | No | TBA |
| Kimi to Boku no Saigo no Senjou, Aruiwa Sekai ga Hajimaru Seisen Season II | 2024-07-10 | 54,661 | 470 | 12 | Yes | TBA |
| Mayonaka Punch | 2024-07-08 | 17,400 | 152 | 12 | No | TBA |
| Kinnikuman: Kanpeki Chоujin Shiso-hen | 2024-07-14 | 4,290 | 26 | 11 | No | TBA |

### Week 3+ (1 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Sengoku Youko: Senma Konton-hen | 2024-07-17 | 9,160 | 43 | 22 | No | TBA |

### TBA (0 eligible shows)
_None currently scheduled in this bucket._

## 5. New & Changed Entries Since Previous Snapshot
_No new shows, removed entries, episode updates, premiere date changes, or eligibility changes since the previous snapshot._

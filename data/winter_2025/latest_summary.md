# Winter 2025 FAL (FakeFAL) — Retrospective Season Summary

## Snapshot Overview
- **Season Folder:** `data/winter_2025/` (`retrospective_sheet` | status: `ended`)
- **Source Archive:** [Shared FAL Spreadsheet](https://docs.google.com/spreadsheets/d/1yFFjCx62Wg9aUXyOQMDs1aSOb8HBwU1vlwUY8lBmSE0) | Participants: `57` | Ace Cap: **`55,000`**
- **Latest Snapshot (UTC):** `2025-03-30T22:01:00Z`
- **Longitudinal History Preserved:** `18` total snapshots across `18` UTC day(s) (`2024-12-01T23:01:00Z` → `2025-03-30T22:01:00Z`, span `118.96` days / `2855.0` hours)
- **Tracked Winter 2025 Entries:** `47` total (`44` eligible, `0` borderline/verify, `3` blacklisted, `0` other ineligible)
- **Season Window (UTC):** `2024-12-29T22:00:00Z` → `2025-03-30T22:00:00Z` | Ace Cap = **`55,000`** Watching+Completed.
- **Full Longitudinal Datasets:** [`shows.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2025/shows.csv) (metadata) | [`history.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2025/history.csv) (slim append-only snapshots) | [`daily_growth.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2025/daily_growth.csv) (daily time-series) | [`fal_weekly.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2025/fal_weekly.csv) (weekly FAL points & discussion). Query arbitrary dates via `python scripts/query_history.py --season winter_2025 --days-ago 5`.

## 1. Leaderboard — FAL Eligible Shows (Ranked by Watching + Completed)

| # | Title (MAL ID) | Watching (W+C) | PTW | Dropped | Favs | Score | Seq? | Eps | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| 1 | [Sakamoto Days](https://myanimelist.net/anime/58939) (`58939`) | 209,150 | 102,396 | 9,286 | 1,755 | 7.62 | No | 11 | Week 2 |
| 2 | [Class no Daikirai na Joshi to Kekkon suru Koto ni Natta.](https://myanimelist.net/anime/59135) (`59135`) | 72,604 | 34,652 | 5,071 | 630 | 6.82 | No | 12 | Week 1 |
| 3 | [Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 2nd Season](https://myanimelist.net/anime/57616) (`57616`) | 65,038 | 49,110 | 1,725 | 928 | 8.06 | Yes | 12 | Week 2 |
| 4 | [Zenshuu.](https://myanimelist.net/anime/58502) (`58502`) | 63,952 | 40,531 | 5,405 | 564 | 7.60 | No | 12 | Week 1 |
| 5 | [Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu](https://myanimelist.net/anime/55997) (`55997`) | 61,399 | 33,629 | 5,270 | 309 | 6.73 | No | 12 | Week 2 |
| 6 | [Izure Saikyou no Renkinjutsushi?](https://myanimelist.net/anime/58822) (`58822`) | 57,543 | 17,559 | 2,781 | 220 | 6.60 | No | 12 | Week 2 |
| 7 | [Salaryman ga Isekai ni Ittara Shitennou ni Natta Hanashi](https://myanimelist.net/anime/59349) (`59349`) | 52,601 | 22,327 | 5,477 | 197 | 6.61 | No | 12 | Week 2 |
| 8 | [Watashi no Shiawase na Kekkon 2nd Season](https://myanimelist.net/anime/56701) (`56701`) | 51,612 | 56,135 | 1,697 | 498 | 7.66 | Yes | 13 | Week 2 |
| 9 | [Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta](https://myanimelist.net/anime/59144) (`59144`) | 49,037 | 21,450 | 5,183 | 200 | 6.33 | No | 12 | Week 2 |
| 10 | [Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai](https://myanimelist.net/anime/58853) (`58853`) | 48,791 | 31,016 | 5,978 | 332 | 6.58 | No | 12 | Week 2 |
| 11 | [Hazure Skill "Kinomi Master": Skill no Mi (Tabetara Shinu) wo Mugen ni Taberareru You ni Natta Ken ni Tsuite](https://myanimelist.net/anime/59002) (`59002`) | 44,699 | 16,291 | 6,964 | 225 | 5.77 | No | 12 | Week 2 |
| 12 | [Honey Lemon Soda](https://myanimelist.net/anime/58271) (`58271`) | 43,790 | 39,496 | 5,473 | 417 | 7.15 | No | 12 | Week 2 |
| 13 | [Kono Kaisha ni Suki na Hito ga Imasu](https://myanimelist.net/anime/59361) (`59361`) | 43,297 | 41,531 | 2,990 | 349 | 7.56 | No | 12 | Week 2 |
| 14 | [Botsuraku Yotei no Kizoku dakedo, Hima Datta kara Mahou wo Kiwametemita](https://myanimelist.net/anime/58437) (`58437`) | 40,550 | 12,910 | 4,504 | 112 | 6.06 | No | 12 | Week 2 |
| 15 | [Akuyaku Reijou Tensei Ojisan](https://myanimelist.net/anime/57719) (`57719`) | 40,365 | 20,345 | 2,192 | 207 | 7.48 | No | 12 | Week 2 |
| 16 | [Ameku Takao no Suiri Karte](https://myanimelist.net/anime/58600) (`58600`) | 37,290 | 26,614 | 4,255 | 207 | 7.12 | No | 12 | Week 1 |
| 17 | [A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu.](https://myanimelist.net/anime/59730) (`59730`) | 36,770 | 17,525 | 2,715 | 149 | 6.67 | No | 25 | Week 2 |
| 18 | [Around 40 Otoko no Isekai Tsuuhan](https://myanimelist.net/anime/59561) (`59561`) | 35,539 | 15,935 | 3,059 | 132 | 6.33 | No | 13 | Week 2 |
| 19 | [Nihon e Youkoso Elf-san.](https://myanimelist.net/anime/57648) (`57648`) | 34,849 | 24,401 | 2,242 | 198 | 7.29 | No | 12 | Week 2 |
| 20 | [Magic Maker: Isekai Mahou no Tsukurikata](https://myanimelist.net/anime/59265) (`59265`) | 32,806 | 12,142 | 2,717 | 87 | 6.84 | No | 12 | Week 2 |
| 21 | [S-Rank Monster no "Behemoth" dakedo, Neko to Machigawarete Elf Musume no Pet toshite Kurashitemasu](https://myanimelist.net/anime/58473) (`58473`) | 32,619 | 20,847 | 4,745 | 200 | 5.81 | No | 12 | Week 1 |
| 22 | [Medalist](https://myanimelist.net/anime/55318) (`55318`) | 28,209 | 21,674 | 842 | 276 | 8.39 | No | 13 | Week 1 |
| 23 | [Ao no Exorcist: Yosuga-hen](https://myanimelist.net/anime/59226) (`59226`) | 27,594 | 27,039 | 354 | 155 | 7.97 | No | 12 | Week 1 |
| 24 | [Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru](https://myanimelist.net/anime/55842) (`55842`) | 27,015 | 21,068 | 3,370 | 129 | 7.10 | No | 12 | Week 1 |
| 25 | [Jibaku Shounen Hanako-kun 2](https://myanimelist.net/anime/53924) (`53924`) | 25,570 | 42,993 | 656 | 484 | 7.96 | Yes | 12 | Week 2 |
| 26 | [Sentai Red Isekai de Boukensha ni Naru](https://myanimelist.net/anime/59514) (`59514`) | 23,024 | 15,200 | 3,175 | 140 | 6.85 | No | 12 | Week 2 |
| 27 | [Übel Blatt](https://myanimelist.net/anime/58216) (`58216`) | 21,584 | 22,914 | 5,119 | 125 | 6.20 | No | ? | Week 2 |
| 28 | [Unnamed Memory Act.2](https://myanimelist.net/anime/59142) (`59142`) | 21,246 | 23,462 | 1,220 | 241 | 7.06 | No | 12 | Week 2 |
| 29 | [NEET Kunoichi to Nazeka Dousei Hajimemashita](https://myanimelist.net/anime/58082) (`58082`) | 17,554 | 19,669 | 4,393 | 125 | 6.11 | No | 24 | Week 1 |
| 30 | [Ishura 2nd Season](https://myanimelist.net/anime/58484) (`58484`) | 14,896 | 15,891 | 498 | 119 | 7.22 | Yes | 12 | Week 2 |
| 31 | [Hana wa Saku, Shura no Gotoku](https://myanimelist.net/anime/59055) (`59055`) | 14,264 | 16,174 | 1,737 | 84 | 7.18 | No | 12 | Week 2 |
| 32 | [Kisaki Kyouiku kara Nigetai Watashi](https://myanimelist.net/anime/57050) (`57050`) | 13,723 | 10,253 | 4,260 | 88 | 5.59 | No | 12 | Week 1 |
| 33 | [BanG Dream! Ave Mujica](https://myanimelist.net/anime/56653) (`56653`) | 11,482 | 10,272 | 619 | 444 | 8.14 | No | 13 | Week 1 |
| 34 | [Douse, Koishite Shimaunda.](https://myanimelist.net/anime/58259) (`58259`) | 11,438 | 13,195 | 3,005 | 79 | 6.05 | No | 12 | Week 2 |
| 35 | [Tasokare Hotel](https://myanimelist.net/anime/59136) (`59136`) | 11,214 | 11,451 | 1,487 | 79 | 7.17 | No | 12 | Week 2 |
| 36 | [Momentary Lily](https://myanimelist.net/anime/58739) (`58739`) | 7,970 | 9,040 | 3,134 | 53 | 5.92 | No | 13 | Week 1 |
| 37 | [Sorairo Utility (TV)](https://myanimelist.net/anime/58066) (`58066`) | 7,766 | 7,587 | 1,052 | 36 | 7.14 | No | 12 | Week 1 |
| 38 | [Mahoutsukai no Yakusoku](https://myanimelist.net/anime/57152) (`57152`) | 7,324 | 10,668 | 3,210 | 76 | 5.56 | No | 12 | Week 2 |
| 39 | [Grisaia: Phantom Trigger](https://myanimelist.net/anime/51119) (`51119`) | 7,290 | 20,689 | 1,183 | 84 | 6.40 | No | 13 | Week 1 |
| 40 | [Babanbabanban Vampire](https://myanimelist.net/anime/58265) (`58265`) | 6,275 | 7,418 | 1,498 | 58 | 6.57 | No | ? | Week 2 |
| 41 | [Farmagia](https://myanimelist.net/anime/59113) (`59113`) | 5,396 | 5,265 | 2,332 | 29 | 5.69 | No | 12 | Week 2 |
| 42 | [Sousei no Aquarion: Myth of Emotions](https://myanimelist.net/anime/54769) (`54769`) | 1,415 | 2,278 | 612 | 8 | 5.59 | No | 12 | Week 2 |
| 43 | [Mahoutsukai Precure!! Mirai Days](https://myanimelist.net/anime/54717) (`54717`) | 1,411 | 2,764 | 174 | 20 | 7.27 | No | 12 | Week 2 |
| 44 | [UniteUp! Uni:Birth](https://myanimelist.net/anime/56135) (`56135`) | 1,214 | 2,319 | 220 | 19 | 6.87 | No | 12 | Week 2 |

### Explicitly Blacklisted Winter 2025 Shows (Ineligible per FAL Rules)
- **Ore dake Level Up na Ken Season 2: Arise from the Shadow** (`58567`) — Watching: `375,811`, Members: `470,828`, Favs: `7,293`, Aired: `2025-01-04`
- **Kusuriya no Hitorigoto 2nd Season** (`58514`) — Watching: `145,334`, Members: `244,969`, Favs: `1,978`, Aired: `2025-01-10`
- **Dr. Stone: Science Future** (`57592`) — Watching: `112,934`, Members: `194,524`, Favs: `824`, Aired: `2025-01-09`

## 2. Growth Velocity Tables (Eligible Shows)
_Legend: 🔥 = annualized weekly pace >= 5,000 PTW/wk (breakout trigger); ⭐ = >= 2,000 PTW/wk (watchlist trigger)._

### 24-Hour Growth
_Insufficient history for 24-hour growth (need snapshot >= 12h old; current span: 2855.0h across 18 snapshot(s))._

### 3-Day Growth
_Insufficient history for 3-day growth (need snapshot >= 48h old; current span: 2855.0h across 18 snapshot(s))._

### 7-Day Growth (vs. `2025-03-23T22:01:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Medalist | 21,674 | +859 | +4.13% | +859 | No | Week 1 |
| 2 | Zenshuu. | 40,531 | +668 | +1.68% | +668 | No | Week 1 |
| 3 | Ameku Takao no Suiri Karte | 26,614 | +421 | +1.61% | +421 | No | Week 1 |
| 4 | A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 17,525 | +415 | +2.43% | +415 | No | Week 2 |
| 5 | Kono Kaisha ni Suki na Hito ga Imasu | 41,531 | +388 | +0.94% | +388 | No | Week 2 |
| 6 | Tasokare Hotel | 11,451 | +276 | +2.47% | +276 | No | Week 2 |
| 7 | Sentai Red Isekai de Boukensha ni Naru | 15,200 | +254 | +1.70% | +254 | No | Week 2 |
| 8 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 21,068 | +214 | +1.03% | +214 | No | Week 1 |
| 9 | Jibaku Shounen Hanako-kun 2 | 42,993 | +180 | +0.42% | +180 | Yes | Week 2 |
| 10 | Sorairo Utility (TV) | 7,587 | +175 | +2.36% | +175 | No | Week 1 |
| 11 | Hana wa Saku, Shura no Gotoku | 16,174 | +165 | +1.03% | +165 | No | Week 2 |
| 12 | BanG Dream! Ave Mujica | 10,272 | +158 | +1.56% | +158 | No | Week 1 |
| 13 | Around 40 Otoko no Isekai Tsuuhan | 15,935 | +134 | +0.85% | +134 | No | Week 2 |
| 14 | Momentary Lily | 9,040 | +85 | +0.95% | +85 | No | Week 1 |
| 15 | Ao no Exorcist: Yosuga-hen | 27,039 | +81 | +0.30% | +81 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Medalist | 20,815 | 21,674 | +859 | +4.13% | No | Week 1 |
| 2 | Tasokare Hotel | 11,175 | 11,451 | +276 | +2.47% | No | Week 2 |
| 3 | A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 17,110 | 17,525 | +415 | +2.43% | No | Week 2 |
| 4 | Sorairo Utility (TV) | 7,412 | 7,587 | +175 | +2.36% | No | Week 1 |
| 5 | Sentai Red Isekai de Boukensha ni Naru | 14,946 | 15,200 | +254 | +1.70% | No | Week 2 |
| 6 | Zenshuu. | 39,863 | 40,531 | +668 | +1.68% | No | Week 1 |
| 7 | Ameku Takao no Suiri Karte | 26,193 | 26,614 | +421 | +1.61% | No | Week 1 |
| 8 | BanG Dream! Ave Mujica | 10,114 | 10,272 | +158 | +1.56% | No | Week 1 |
| 9 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 20,854 | 21,068 | +214 | +1.03% | No | Week 1 |
| 10 | Hana wa Saku, Shura no Gotoku | 16,009 | 16,174 | +165 | +1.03% | No | Week 2 |
| 11 | Momentary Lily | 8,955 | 9,040 | +85 | +0.95% | No | Week 1 |
| 12 | Kono Kaisha ni Suki na Hito ga Imasu | 41,143 | 41,531 | +388 | +0.94% | No | Week 2 |
| 13 | Around 40 Otoko no Isekai Tsuuhan | 15,801 | 15,935 | +134 | +0.85% | No | Week 2 |
| 14 | UniteUp! Uni:Birth | 2,308 | 2,319 | +11 | +0.48% | No | Week 2 |
| 15 | Jibaku Shounen Hanako-kun 2 | 42,813 | 42,993 | +180 | +0.42% | Yes | Week 2 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Zenshuu. | 564 | +155 | +37.90% | 40,531 | No | Week 1 |
| 2 | Sakamoto Days | 1,755 | +78 | +4.65% | 102,396 | No | Week 2 |
| 3 | BanG Dream! Ave Mujica | 444 | +77 | +20.98% | 10,272 | No | Week 1 |
| 4 | Medalist | 276 | +72 | +35.29% | 21,674 | No | Week 1 |
| 5 | Honey Lemon Soda | 417 | +48 | +13.01% | 39,496 | No | Week 2 |
| 6 | Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 2nd Season | 928 | +47 | +5.33% | 49,110 | Yes | Week 2 |
| 7 | Kono Kaisha ni Suki na Hito ga Imasu | 349 | +35 | +11.15% | 41,531 | No | Week 2 |
| 8 | Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 332 | +33 | +11.04% | 31,016 | No | Week 2 |
| 9 | Akuyaku Reijou Tensei Ojisan | 207 | +31 | +17.61% | 20,345 | No | Week 2 |
| 10 | Class no Daikirai na Joshi to Kekkon suru Koto ni Natta. | 630 | +25 | +4.13% | 34,652 | No | Week 1 |
| 11 | Jibaku Shounen Hanako-kun 2 | 484 | +24 | +5.22% | 42,993 | Yes | Week 2 |
| 12 | Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 309 | +23 | +8.04% | 33,629 | No | Week 2 |
| 13 | Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta | 200 | +18 | +9.89% | 21,450 | No | Week 2 |
| 14 | Ao no Exorcist: Yosuga-hen | 155 | +15 | +10.71% | 27,039 | No | Week 1 |
| 15 | Unnamed Memory Act.2 | 241 | +14 | +6.17% | 23,462 | No | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Zenshuu. | 409 | 564 | +155 | +37.90% | No | Week 1 |
| 2 | Medalist | 204 | 276 | +72 | +35.29% | No | Week 1 |
| 3 | BanG Dream! Ave Mujica | 367 | 444 | +77 | +20.98% | No | Week 1 |
| 4 | Akuyaku Reijou Tensei Ojisan | 176 | 207 | +31 | +17.61% | No | Week 2 |
| 5 | Magic Maker: Isekai Mahou no Tsukurikata | 76 | 87 | +11 | +14.47% | No | Week 2 |
| 6 | Babanbabanban Vampire | 51 | 58 | +7 | +13.73% | No | Week 2 |
| 7 | Honey Lemon Soda | 369 | 417 | +48 | +13.01% | No | Week 2 |
| 8 | Kono Kaisha ni Suki na Hito ga Imasu | 314 | 349 | +35 | +11.15% | No | Week 2 |
| 9 | Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 299 | 332 | +33 | +11.04% | No | Week 2 |
| 10 | Ao no Exorcist: Yosuga-hen | 140 | 155 | +15 | +10.71% | No | Week 1 |
| 11 | Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta | 182 | 200 | +18 | +9.89% | No | Week 2 |
| 12 | Tasokare Hotel | 72 | 79 | +7 | +9.72% | No | Week 2 |
| 13 | Sentai Red Isekai de Boukensha ni Naru | 129 | 140 | +11 | +8.53% | No | Week 2 |
| 14 | Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 286 | 309 | +23 | +8.04% | No | Week 2 |
| 15 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 120 | 129 | +9 | +7.50% | No | Week 1 |

### 14-Day Growth (vs. `2025-03-16T22:01:00Z`, Δ `336.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Zenshuu. | 40,531 | +1,771 | +4.57% | +886 | No | Week 1 |
| 2 | Medalist | 21,674 | +1,567 | +7.79% | +784 | No | Week 1 |
| 3 | Kono Kaisha ni Suki na Hito ga Imasu | 41,531 | +1,393 | +3.47% | +696 | No | Week 2 |
| 4 | Ameku Takao no Suiri Karte | 26,614 | +1,020 | +3.99% | +510 | No | Week 1 |
| 5 | A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 17,525 | +821 | +4.91% | +410 | No | Week 2 |
| 6 | Sentai Red Isekai de Boukensha ni Naru | 15,200 | +617 | +4.23% | +308 | No | Week 2 |
| 7 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 21,068 | +598 | +2.92% | +299 | No | Week 1 |
| 8 | Hana wa Saku, Shura no Gotoku | 16,174 | +515 | +3.29% | +258 | No | Week 2 |
| 9 | Tasokare Hotel | 11,451 | +515 | +4.71% | +258 | No | Week 2 |
| 10 | Nihon e Youkoso Elf-san. | 24,401 | +484 | +2.02% | +242 | No | Week 2 |
| 11 | Jibaku Shounen Hanako-kun 2 | 42,993 | +476 | +1.12% | +238 | Yes | Week 2 |
| 12 | BanG Dream! Ave Mujica | 10,272 | +467 | +4.76% | +234 | No | Week 1 |
| 13 | Around 40 Otoko no Isekai Tsuuhan | 15,935 | +441 | +2.85% | +220 | No | Week 2 |
| 14 | Sorairo Utility (TV) | 7,587 | +325 | +4.48% | +162 | No | Week 1 |
| 15 | Honey Lemon Soda | 39,496 | +298 | +0.76% | +149 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Medalist | 20,107 | 21,674 | +1,567 | +7.79% | No | Week 1 |
| 2 | A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 16,704 | 17,525 | +821 | +4.91% | No | Week 2 |
| 3 | BanG Dream! Ave Mujica | 9,805 | 10,272 | +467 | +4.76% | No | Week 1 |
| 4 | Tasokare Hotel | 10,936 | 11,451 | +515 | +4.71% | No | Week 2 |
| 5 | Zenshuu. | 38,760 | 40,531 | +1,771 | +4.57% | No | Week 1 |
| 6 | Sorairo Utility (TV) | 7,262 | 7,587 | +325 | +4.48% | No | Week 1 |
| 7 | Sentai Red Isekai de Boukensha ni Naru | 14,583 | 15,200 | +617 | +4.23% | No | Week 2 |
| 8 | Ameku Takao no Suiri Karte | 25,594 | 26,614 | +1,020 | +3.99% | No | Week 1 |
| 9 | Kono Kaisha ni Suki na Hito ga Imasu | 40,138 | 41,531 | +1,393 | +3.47% | No | Week 2 |
| 10 | Hana wa Saku, Shura no Gotoku | 15,659 | 16,174 | +515 | +3.29% | No | Week 2 |
| 11 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 20,470 | 21,068 | +598 | +2.92% | No | Week 1 |
| 12 | Around 40 Otoko no Isekai Tsuuhan | 15,494 | 15,935 | +441 | +2.85% | No | Week 2 |
| 13 | Momentary Lily | 8,810 | 9,040 | +230 | +2.61% | No | Week 1 |
| 14 | Nihon e Youkoso Elf-san. | 23,917 | 24,401 | +484 | +2.02% | No | Week 2 |
| 15 | Farmagia | 5,162 | 5,265 | +103 | +2.00% | No | Week 2 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Zenshuu. | 564 | +230 | +68.86% | 40,531 | No | Week 1 |
| 2 | Sakamoto Days | 1,755 | +156 | +9.76% | 102,396 | No | Week 2 |
| 3 | BanG Dream! Ave Mujica | 444 | +105 | +30.97% | 10,272 | No | Week 1 |
| 4 | Medalist | 276 | +89 | +47.59% | 21,674 | No | Week 1 |
| 5 | Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 2nd Season | 928 | +76 | +8.92% | 49,110 | Yes | Week 2 |
| 6 | Class no Daikirai na Joshi to Kekkon suru Koto ni Natta. | 630 | +75 | +13.51% | 34,652 | No | Week 1 |
| 7 | Honey Lemon Soda | 417 | +75 | +21.93% | 39,496 | No | Week 2 |
| 8 | Kono Kaisha ni Suki na Hito ga Imasu | 349 | +44 | +14.43% | 41,531 | No | Week 2 |
| 9 | Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 332 | +41 | +14.09% | 31,016 | No | Week 2 |
| 10 | Akuyaku Reijou Tensei Ojisan | 207 | +38 | +22.49% | 20,345 | No | Week 2 |
| 11 | Jibaku Shounen Hanako-kun 2 | 484 | +34 | +7.56% | 42,993 | Yes | Week 2 |
| 12 | Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 309 | +34 | +12.36% | 33,629 | No | Week 2 |
| 13 | Ao no Exorcist: Yosuga-hen | 155 | +32 | +26.02% | 27,039 | No | Week 1 |
| 14 | Salaryman ga Isekai ni Ittara Shitennou ni Natta Hanashi | 197 | +27 | +15.88% | 22,327 | No | Week 2 |
| 15 | Watashi no Shiawase na Kekkon 2nd Season | 498 | +25 | +5.29% | 56,135 | Yes | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Zenshuu. | 334 | 564 | +230 | +68.86% | No | Week 1 |
| 2 | Medalist | 187 | 276 | +89 | +47.59% | No | Week 1 |
| 3 | BanG Dream! Ave Mujica | 339 | 444 | +105 | +30.97% | No | Week 1 |
| 4 | Ao no Exorcist: Yosuga-hen | 123 | 155 | +32 | +26.02% | No | Week 1 |
| 5 | Magic Maker: Isekai Mahou no Tsukurikata | 70 | 87 | +17 | +24.29% | No | Week 2 |
| 6 | Akuyaku Reijou Tensei Ojisan | 169 | 207 | +38 | +22.49% | No | Week 2 |
| 7 | Honey Lemon Soda | 342 | 417 | +75 | +21.93% | No | Week 2 |
| 8 | Babanbabanban Vampire | 48 | 58 | +10 | +20.83% | No | Week 2 |
| 9 | Tasokare Hotel | 66 | 79 | +13 | +19.70% | No | Week 2 |
| 10 | Sorairo Utility (TV) | 31 | 36 | +5 | +16.13% | No | Week 1 |
| 11 | Salaryman ga Isekai ni Ittara Shitennou ni Natta Hanashi | 170 | 197 | +27 | +15.88% | No | Week 2 |
| 12 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 112 | 129 | +17 | +15.18% | No | Week 1 |
| 13 | Kono Kaisha ni Suki na Hito ga Imasu | 305 | 349 | +44 | +14.43% | No | Week 2 |
| 14 | Botsuraku Yotei no Kizoku dakedo, Hima Datta kara Mahou wo Kiwametemita | 98 | 112 | +14 | +14.29% | No | Week 2 |
| 15 | Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 291 | 332 | +41 | +14.09% | No | Week 2 |

### Cumulative Growth Since First Snapshot (119.0 days) (vs. `2024-12-01T23:01:00Z`, Δ `2855.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Sakamoto Days | 102,396 | +27,247 | +36.26% | +1,603 | No | Week 2 |
| 2 | Zenshuu. | 40,531 | +27,231 | +204.74% | +1,602 | No | Week 1 |
| 3 | Kono Kaisha ni Suki na Hito ga Imasu | 41,531 | +26,998 | +185.77% | +1,589 | No | Week 2 |
| 4 | Ameku Takao no Suiri Karte | 26,614 | +18,517 | +228.69% | +1,090 | No | Week 1 |
| 5 | Honey Lemon Soda | 39,496 | +15,206 | +62.60% | +895 | No | Week 2 |
| 6 | Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 33,629 | +15,184 | +82.32% | +893 | No | Week 2 |
| 7 | Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 31,016 | +14,395 | +86.61% | +847 | No | Week 2 |
| 8 | Nihon e Youkoso Elf-san. | 24,401 | +13,670 | +127.39% | +804 | No | Week 2 |
| 9 | Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta | 21,450 | +13,584 | +172.69% | +799 | No | Week 2 |
| 10 | Salaryman ga Isekai ni Ittara Shitennou ni Natta Hanashi | 22,327 | +12,938 | +137.80% | +761 | No | Week 2 |
| 11 | Class no Daikirai na Joshi to Kekkon suru Koto ni Natta. | 34,652 | +12,342 | +55.32% | +726 | No | Week 1 |
| 12 | Around 40 Otoko no Isekai Tsuuhan | 15,935 | +12,077 | +313.04% | +711 | No | Week 2 |
| 13 | Medalist | 21,674 | +11,463 | +112.26% | +675 | No | Week 1 |
| 14 | Hazure Skill "Kinomi Master": Skill no Mi (Tabetara Shinu) wo Mugen ni Taberareru You ni Natta Ken ni Tsuite | 16,291 | +10,873 | +200.68% | +640 | No | Week 2 |
| 15 | S-Rank Monster no "Behemoth" dakedo, Neko to Machigawarete Elf Musume no Pet toshite Kurashitemasu | 20,847 | +10,450 | +100.51% | +615 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Around 40 Otoko no Isekai Tsuuhan | 3,858 | 15,935 | +12,077 | +313.04% | No | Week 2 |
| 2 | Farmagia | 1,320 | 5,265 | +3,945 | +298.86% | No | Week 2 |
| 3 | Ameku Takao no Suiri Karte | 8,097 | 26,614 | +18,517 | +228.69% | No | Week 1 |
| 4 | Zenshuu. | 13,300 | 40,531 | +27,231 | +204.74% | No | Week 1 |
| 5 | Hazure Skill "Kinomi Master": Skill no Mi (Tabetara Shinu) wo Mugen ni Taberareru You ni Natta Ken ni Tsuite | 5,418 | 16,291 | +10,873 | +200.68% | No | Week 2 |
| 6 | Tasokare Hotel | 3,852 | 11,451 | +7,599 | +197.27% | No | Week 2 |
| 7 | Kono Kaisha ni Suki na Hito ga Imasu | 14,533 | 41,531 | +26,998 | +185.77% | No | Week 2 |
| 8 | Magic Maker: Isekai Mahou no Tsukurikata | 4,299 | 12,142 | +7,843 | +182.44% | No | Week 2 |
| 9 | Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta | 7,866 | 21,450 | +13,584 | +172.69% | No | Week 2 |
| 10 | Sentai Red Isekai de Boukensha ni Naru | 5,901 | 15,200 | +9,299 | +157.58% | No | Week 2 |
| 11 | Salaryman ga Isekai ni Ittara Shitennou ni Natta Hanashi | 9,389 | 22,327 | +12,938 | +137.80% | No | Week 2 |
| 12 | A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 7,426 | 17,525 | +10,099 | +136.00% | No | Week 2 |
| 13 | Nihon e Youkoso Elf-san. | 10,731 | 24,401 | +13,670 | +127.39% | No | Week 2 |
| 14 | Momentary Lily | 4,072 | 9,040 | +4,968 | +122.00% | No | Week 1 |
| 15 | Medalist | 10,211 | 21,674 | +11,463 | +112.26% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Sakamoto Days | 1,755 | +1,410 | +408.70% | 102,396 | No | Week 2 |
| 2 | Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 2nd Season | 928 | +565 | +155.65% | 49,110 | Yes | Week 2 |
| 3 | Zenshuu. | 564 | +527 | +1424.32% | 40,531 | No | Week 1 |
| 4 | Class no Daikirai na Joshi to Kekkon suru Koto ni Natta. | 630 | +483 | +328.57% | 34,652 | No | Week 1 |
| 5 | BanG Dream! Ave Mujica | 444 | +416 | +1485.71% | 10,272 | No | Week 1 |
| 6 | Honey Lemon Soda | 417 | +357 | +595.00% | 39,496 | No | Week 2 |
| 7 | Watashi no Shiawase na Kekkon 2nd Season | 498 | +315 | +172.13% | 56,135 | Yes | Week 2 |
| 8 | Jibaku Shounen Hanako-kun 2 | 484 | +303 | +167.40% | 42,993 | Yes | Week 2 |
| 9 | Kono Kaisha ni Suki na Hito ga Imasu | 349 | +299 | +598.00% | 41,531 | No | Week 2 |
| 10 | Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 332 | +265 | +395.52% | 31,016 | No | Week 2 |
| 11 | Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 309 | +264 | +586.67% | 33,629 | No | Week 2 |
| 12 | Medalist | 276 | +262 | +1871.43% | 21,674 | No | Week 1 |
| 13 | Hazure Skill "Kinomi Master": Skill no Mi (Tabetara Shinu) wo Mugen ni Taberareru You ni Natta Ken ni Tsuite | 225 | +203 | +922.73% | 16,291 | No | Week 2 |
| 14 | Ameku Takao no Suiri Karte | 207 | +194 | +1492.31% | 26,614 | No | Week 1 |
| 15 | Akuyaku Reijou Tensei Ojisan | 207 | +185 | +840.91% | 20,345 | No | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | BanG Dream! Ave Mujica | 28 | 444 | +416 | +1485.71% | No | Week 1 |
| 2 | Zenshuu. | 37 | 564 | +527 | +1424.32% | No | Week 1 |
| 3 | Hazure Skill "Kinomi Master": Skill no Mi (Tabetara Shinu) wo Mugen ni Taberareru You ni Natta Ken ni Tsuite | 22 | 225 | +203 | +922.73% | No | Week 2 |
| 4 | Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta | 21 | 200 | +179 | +852.38% | No | Week 2 |
| 5 | Akuyaku Reijou Tensei Ojisan | 22 | 207 | +185 | +840.91% | No | Week 2 |
| 6 | A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 21 | 149 | +128 | +609.52% | No | Week 2 |
| 7 | Kono Kaisha ni Suki na Hito ga Imasu | 50 | 349 | +299 | +598.00% | No | Week 2 |
| 8 | Honey Lemon Soda | 60 | 417 | +357 | +595.00% | No | Week 2 |
| 9 | Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 45 | 309 | +264 | +586.67% | No | Week 2 |
| 10 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 21 | 129 | +108 | +514.29% | No | Week 1 |
| 11 | Sentai Red Isekai de Boukensha ni Naru | 24 | 140 | +116 | +483.33% | No | Week 2 |
| 12 | Salaryman ga Isekai ni Ittara Shitennou ni Natta Hanashi | 34 | 197 | +163 | +479.41% | No | Week 2 |
| 13 | Übel Blatt | 22 | 125 | +103 | +468.18% | No | Week 2 |
| 14 | Sakamoto Days | 345 | 1,755 | +1,410 | +408.70% | No | Week 2 |
| 15 | Izure Saikyou no Renkinjutsushi? | 44 | 220 | +176 | +400.00% | No | Week 2 |

### Since Prior Snapshot (168.0h) (vs. `2025-03-23T22:01:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Medalist | 21,674 | +859 | +4.13% | +859 | No | Week 1 |
| 2 | Zenshuu. | 40,531 | +668 | +1.68% | +668 | No | Week 1 |
| 3 | Ameku Takao no Suiri Karte | 26,614 | +421 | +1.61% | +421 | No | Week 1 |
| 4 | A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 17,525 | +415 | +2.43% | +415 | No | Week 2 |
| 5 | Kono Kaisha ni Suki na Hito ga Imasu | 41,531 | +388 | +0.94% | +388 | No | Week 2 |
| 6 | Tasokare Hotel | 11,451 | +276 | +2.47% | +276 | No | Week 2 |
| 7 | Sentai Red Isekai de Boukensha ni Naru | 15,200 | +254 | +1.70% | +254 | No | Week 2 |
| 8 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 21,068 | +214 | +1.03% | +214 | No | Week 1 |
| 9 | Jibaku Shounen Hanako-kun 2 | 42,993 | +180 | +0.42% | +180 | Yes | Week 2 |
| 10 | Sorairo Utility (TV) | 7,587 | +175 | +2.36% | +175 | No | Week 1 |
| 11 | Hana wa Saku, Shura no Gotoku | 16,174 | +165 | +1.03% | +165 | No | Week 2 |
| 12 | BanG Dream! Ave Mujica | 10,272 | +158 | +1.56% | +158 | No | Week 1 |
| 13 | Around 40 Otoko no Isekai Tsuuhan | 15,935 | +134 | +0.85% | +134 | No | Week 2 |
| 14 | Momentary Lily | 9,040 | +85 | +0.95% | +85 | No | Week 1 |
| 15 | Ao no Exorcist: Yosuga-hen | 27,039 | +81 | +0.30% | +81 | No | Week 1 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Medalist | 20,815 | 21,674 | +859 | +4.13% | No | Week 1 |
| 2 | Tasokare Hotel | 11,175 | 11,451 | +276 | +2.47% | No | Week 2 |
| 3 | A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 17,110 | 17,525 | +415 | +2.43% | No | Week 2 |
| 4 | Sorairo Utility (TV) | 7,412 | 7,587 | +175 | +2.36% | No | Week 1 |
| 5 | Sentai Red Isekai de Boukensha ni Naru | 14,946 | 15,200 | +254 | +1.70% | No | Week 2 |
| 6 | Zenshuu. | 39,863 | 40,531 | +668 | +1.68% | No | Week 1 |
| 7 | Ameku Takao no Suiri Karte | 26,193 | 26,614 | +421 | +1.61% | No | Week 1 |
| 8 | BanG Dream! Ave Mujica | 10,114 | 10,272 | +158 | +1.56% | No | Week 1 |
| 9 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 20,854 | 21,068 | +214 | +1.03% | No | Week 1 |
| 10 | Hana wa Saku, Shura no Gotoku | 16,009 | 16,174 | +165 | +1.03% | No | Week 2 |
| 11 | Momentary Lily | 8,955 | 9,040 | +85 | +0.95% | No | Week 1 |
| 12 | Kono Kaisha ni Suki na Hito ga Imasu | 41,143 | 41,531 | +388 | +0.94% | No | Week 2 |
| 13 | Around 40 Otoko no Isekai Tsuuhan | 15,801 | 15,935 | +134 | +0.85% | No | Week 2 |
| 14 | UniteUp! Uni:Birth | 2,308 | 2,319 | +11 | +0.48% | No | Week 2 |
| 15 | Jibaku Shounen Hanako-kun 2 | 42,813 | 42,993 | +180 | +0.42% | Yes | Week 2 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Zenshuu. | 564 | +155 | +37.90% | 40,531 | No | Week 1 |
| 2 | Sakamoto Days | 1,755 | +78 | +4.65% | 102,396 | No | Week 2 |
| 3 | BanG Dream! Ave Mujica | 444 | +77 | +20.98% | 10,272 | No | Week 1 |
| 4 | Medalist | 276 | +72 | +35.29% | 21,674 | No | Week 1 |
| 5 | Honey Lemon Soda | 417 | +48 | +13.01% | 39,496 | No | Week 2 |
| 6 | Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 2nd Season | 928 | +47 | +5.33% | 49,110 | Yes | Week 2 |
| 7 | Kono Kaisha ni Suki na Hito ga Imasu | 349 | +35 | +11.15% | 41,531 | No | Week 2 |
| 8 | Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 332 | +33 | +11.04% | 31,016 | No | Week 2 |
| 9 | Akuyaku Reijou Tensei Ojisan | 207 | +31 | +17.61% | 20,345 | No | Week 2 |
| 10 | Class no Daikirai na Joshi to Kekkon suru Koto ni Natta. | 630 | +25 | +4.13% | 34,652 | No | Week 1 |
| 11 | Jibaku Shounen Hanako-kun 2 | 484 | +24 | +5.22% | 42,993 | Yes | Week 2 |
| 12 | Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 309 | +23 | +8.04% | 33,629 | No | Week 2 |
| 13 | Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta | 200 | +18 | +9.89% | 21,450 | No | Week 2 |
| 14 | Ao no Exorcist: Yosuga-hen | 155 | +15 | +10.71% | 27,039 | No | Week 1 |
| 15 | Unnamed Memory Act.2 | 241 | +14 | +6.17% | 23,462 | No | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Zenshuu. | 409 | 564 | +155 | +37.90% | No | Week 1 |
| 2 | Medalist | 204 | 276 | +72 | +35.29% | No | Week 1 |
| 3 | BanG Dream! Ave Mujica | 367 | 444 | +77 | +20.98% | No | Week 1 |
| 4 | Akuyaku Reijou Tensei Ojisan | 176 | 207 | +31 | +17.61% | No | Week 2 |
| 5 | Magic Maker: Isekai Mahou no Tsukurikata | 76 | 87 | +11 | +14.47% | No | Week 2 |
| 6 | Babanbabanban Vampire | 51 | 58 | +7 | +13.73% | No | Week 2 |
| 7 | Honey Lemon Soda | 369 | 417 | +48 | +13.01% | No | Week 2 |
| 8 | Kono Kaisha ni Suki na Hito ga Imasu | 314 | 349 | +35 | +11.15% | No | Week 2 |
| 9 | Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 299 | 332 | +33 | +11.04% | No | Week 2 |
| 10 | Ao no Exorcist: Yosuga-hen | 140 | 155 | +15 | +10.71% | No | Week 1 |
| 11 | Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta | 182 | 200 | +18 | +9.89% | No | Week 2 |
| 12 | Tasokare Hotel | 72 | 79 | +7 | +9.72% | No | Week 2 |
| 13 | Sentai Red Isekai de Boukensha ni Naru | 129 | 140 | +11 | +8.53% | No | Week 2 |
| 14 | Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 286 | 309 | +23 | +8.04% | No | Week 2 |
| 15 | Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 120 | 129 | +9 | +7.50% | No | Week 1 |

## 3. Premiere Week Breakdown (Eligible Shows)
_Boundaries: **Week 1** `<= 2025-01-12`, **Week 2** `<= 2025-01-19`, **Week 3+** `> 2025-01-19` (after `2025-02-09` = Week 5 DQ risk), **TBA** = exact day unconfirmed._

### Week 1 (13 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Class no Daikirai na Joshi to Kekkon suru Koto ni Natta. | 2025-01-03 | 34,652 | 630 | 12 | No | TBA |
| Zenshuu. | 2025-01-05 | 40,531 | 564 | 12 | No | TBA |
| Ameku Takao no Suiri Karte | 2025-01-01 | 26,614 | 207 | 12 | No | TBA |
| S-Rank Monster no "Behemoth" dakedo, Neko to Machigawarete Elf Musume no Pet toshite Kurashitemasu | 2025-01-04 | 20,847 | 200 | 12 | No | TBA |
| Medalist | 2025-01-04 | 21,674 | 276 | 13 | No | TBA |
| Ao no Exorcist: Yosuga-hen | 2025-01-04 | 27,039 | 155 | 12 | No | TBA |
| Okinawa de Suki ni Natta Ko ga Hougen Sugite Tsurasugiru | 2025-01-04 | 21,068 | 129 | 12 | No | TBA |
| NEET Kunoichi to Nazeka Dousei Hajimemashita | 2025-01-04 | 19,669 | 125 | 24 | No | TBA |
| Kisaki Kyouiku kara Nigetai Watashi | 2025-01-05 | 10,253 | 88 | 12 | No | TBA |
| BanG Dream! Ave Mujica | 2025-01-02 | 10,272 | 444 | 13 | No | TBA |
| Momentary Lily | 2025-01-02 | 9,040 | 53 | 13 | No | TBA |
| Sorairo Utility (TV) | 2025-01-03 | 7,587 | 36 | 12 | No | TBA |
| Grisaia: Phantom Trigger | 2025-01-01 | 20,689 | 84 | 13 | No | TBA |

### Week 2 (31 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Sakamoto Days | 2025-01-11 | 102,396 | 1,755 | 11 | No | TBA |
| Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 2nd Season | 2025-01-12 | 49,110 | 928 | 12 | Yes | TBA |
| Guild no Uketsukejou desu ga, Zangyou wa Iya nanode Boss wo Solo Toubatsu Shiyou to Omoimasu | 2025-01-10 | 33,629 | 309 | 12 | No | TBA |
| Izure Saikyou no Renkinjutsushi? | 2025-01-08 | 17,559 | 220 | 12 | No | TBA |
| Salaryman ga Isekai ni Ittara Shitennou ni Natta Hanashi | 2025-01-06 | 22,327 | 197 | 12 | No | TBA |
| Watashi no Shiawase na Kekkon 2nd Season | 2025-01-06 | 56,135 | 498 | 13 | Yes | TBA |
| Fuguushoku "Kanteishi" ga Jitsu wa Saikyou Datta | 2025-01-09 | 21,450 | 200 | 12 | No | TBA |
| Kuroiwa Medaka ni Watashi no Kawaii ga Tsuujinai | 2025-01-06 | 31,016 | 332 | 12 | No | TBA |
| Hazure Skill "Kinomi Master": Skill no Mi (Tabetara Shinu) wo Mugen ni Taberareru You ni Natta Ken ni Tsuite | 2025-01-07 | 16,291 | 225 | 12 | No | TBA |
| Honey Lemon Soda | 2025-01-08 | 39,496 | 417 | 12 | No | TBA |
| Kono Kaisha ni Suki na Hito ga Imasu | 2025-01-06 | 41,531 | 349 | 12 | No | TBA |
| Botsuraku Yotei no Kizoku dakedo, Hima Datta kara Mahou wo Kiwametemita | 2025-01-06 | 12,910 | 112 | 12 | No | TBA |
| Akuyaku Reijou Tensei Ojisan | 2025-01-09 | 20,345 | 207 | 12 | No | TBA |
| A-Rank Party wo Ridatsu shita Ore wa, Moto Oshiego-tachi to Meikyuu Shinbu wo Mezasu. | 2025-01-11 | 17,525 | 149 | 25 | No | TBA |
| Around 40 Otoko no Isekai Tsuuhan | 2025-01-09 | 15,935 | 132 | 13 | No | TBA |
| Nihon e Youkoso Elf-san. | 2025-01-10 | 24,401 | 198 | 12 | No | TBA |
| Magic Maker: Isekai Mahou no Tsukurikata | 2025-01-08 | 12,142 | 87 | 12 | No | TBA |
| Jibaku Shounen Hanako-kun 2 | 2025-01-12 | 42,993 | 484 | 12 | Yes | TBA |
| Sentai Red Isekai de Boukensha ni Naru | 2025-01-12 | 15,200 | 140 | 12 | No | TBA |
| Übel Blatt | 2025-01-10 | 22,914 | 125 | ? | No | TBA |
| Unnamed Memory Act.2 | 2025-01-07 | 23,462 | 241 | 12 | No | TBA |
| Ishura 2nd Season | 2025-01-08 | 15,891 | 119 | 12 | Yes | TBA |
| Hana wa Saku, Shura no Gotoku | 2025-01-07 | 16,174 | 84 | 12 | No | TBA |
| Douse, Koishite Shimaunda. | 2025-01-09 | 13,195 | 79 | 12 | No | TBA |
| Tasokare Hotel | 2025-01-08 | 11,451 | 79 | 12 | No | TBA |
| Mahoutsukai no Yakusoku | 2025-01-06 | 10,668 | 76 | 12 | No | TBA |
| Babanbabanban Vampire | 2025-01-11 | 7,418 | 58 | ? | No | TBA |
| Farmagia | 2025-01-10 | 5,265 | 29 | 12 | No | TBA |
| Sousei no Aquarion: Myth of Emotions | 2025-01-09 | 2,278 | 8 | 12 | No | TBA |
| Mahoutsukai Precure!! Mirai Days | 2025-01-11 | 2,764 | 20 | 12 | No | TBA |
| UniteUp! Uni:Birth | 2025-01-11 | 2,319 | 19 | 12 | No | TBA |

### Week 3+ (0 eligible shows)
_None currently scheduled in this bucket._

### TBA (0 eligible shows)
_None currently scheduled in this bucket._

## 5. New & Changed Entries Since Previous Snapshot
_No new shows, removed entries, episode updates, premiere date changes, or eligibility changes since the previous snapshot._

# Summer 2026 FAL (FakeFAL) — Retrospective Season Summary

## Snapshot Overview
- **Season Folder:** `data/summer_2026/` (`retrospective_sheet` | status: `ended`)
- **Source Archive:** [Shared FAL Spreadsheet](https://docs.google.com/spreadsheets/d/1qyQ8Akk84m5XsFHi9BrVIcFCnx1bZkNy-cpPS1oqctU) | Participants: `40` | Ace Cap: **`50,000`**
- **Latest Snapshot (UTC):** `2026-09-27T22:01:00Z`
- **Longitudinal History Preserved:** `14` total snapshots across `14` UTC day(s) (`2026-06-28T22:01:00Z` → `2026-09-27T22:01:00Z`, span `91.00` days / `2184.0` hours)
- **Tracked Summer 2026 Entries:** `63` total (`57` eligible, `0` borderline/verify, `6` blacklisted, `0` other ineligible)
- **Season Window (UTC):** `2026-06-28T22:00:00Z` → `2026-09-27T22:00:00Z` | Ace Cap = **`50,000`** Watching+Completed.
- **Full Longitudinal Datasets:** [`shows.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/summer_2026/shows.csv) (metadata) | [`history.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/summer_2026/history.csv) (slim append-only snapshots) | [`daily_growth.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/summer_2026/daily_growth.csv) (daily time-series) | [`fal_weekly.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/summer_2026/fal_weekly.csv) (weekly FAL points & discussion). Query arbitrary dates via `python scripts/query_history.py --season summer_2026 --days-ago 5`.

## 1. Leaderboard — FAL Eligible Shows (Ranked by Watching + Completed)

| # | Title (MAL ID) | Watching (W+C) | PTW | Dropped | Favs | Score | Seq? | Eps | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| 1 | [Yani Neko](https://myanimelist.net/anime/63403) (`63403`) | 86,287 | 46,474 | 7,433 | 825 | 7.51 | No | ? | Week 1 |
| 2 | [Seihantai na Kimi to Boku 2nd Season](https://myanimelist.net/anime/63832) (`63832`) | 74,436 | 41,557 | 646 | 587 | 8.50 | Yes | ? | Week 1 |
| 3 | [Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den](https://myanimelist.net/anime/61240) (`61240`) | 58,502 | 31,535 | 871 | 531 | 8.24 | No | ? | Week 2 |
| 4 | [Black Torch](https://myanimelist.net/anime/61169) (`61169`) | 58,264 | 39,361 | 5,777 | 289 | 6.69 | No | ? | Week 1 |
| 5 | [Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita.](https://myanimelist.net/anime/62936) (`62936`) | 56,670 | 36,876 | 2,040 | 1,063 | 8.41 | No | ? | Week 2 |
| 6 | [Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru](https://myanimelist.net/anime/59741) (`59741`) | 56,375 | 33,308 | 3,727 | 321 | 6.82 | No | ? | Week 1 |
| 7 | [Rakudai Kenja no Gakuin Musou: Nidome no Tensei, S-Rank Cheat Majutsushi Boukenroku](https://myanimelist.net/anime/63508) (`63508`) | 53,541 | 17,309 | 3,488 | 151 | 6.18 | No | ? | Week 1 |
| 8 | [Clevatess II: Majuu no Ou to Itsuwari no Yuusha Denshou](https://myanimelist.net/anime/62513) (`62513`) | 50,473 | 37,695 | 835 | 233 | 7.74 | Yes | ? | Week 2 |
| 9 | [Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 3rd Season](https://myanimelist.net/anime/62811) (`62811`) | 49,497 | 31,493 | 1,297 | 395 | 8.09 | Yes | ? | Week 1 |
| 10 | [Tenmaku no Jaadugar](https://myanimelist.net/anime/61483) (`61483`) | 49,138 | 39,465 | 1,426 | 667 | 8.40 | No | ? | Week 1 |
| 11 | [Koukaku Kidoutai (TV)](https://myanimelist.net/anime/58929) (`58929`) | 48,579 | 46,041 | 2,099 | 412 | 7.85 | No | ? | Week 2 |
| 12 | [Gaikotsu Kishi-sama, Tadaima Isekai e Odekakechuu II](https://myanimelist.net/anime/60522) (`60522`) | 47,957 | 43,779 | 4,027 | 261 | 6.49 | Yes | ? | Week 1 |
| 13 | [Katainaka no Ossan, Kensei ni Naru II](https://myanimelist.net/anime/61897) (`61897`) | 45,472 | 33,887 | 1,218 | 137 | 7.22 | Yes | ? | Week 2 |
| 14 | [Nijusseiki Denki Mokuroku: Eureka Evrika](https://myanimelist.net/anime/62856) (`62856`) | 43,724 | 46,040 | 2,751 | 431 | 7.54 | No | ? | Week 1 |
| 15 | [Otome Kaijuu Caraméliser](https://myanimelist.net/anime/63150) (`63150`) | 42,190 | 24,258 | 2,799 | 232 | 7.50 | No | ? | Week 1 |
| 16 | [Saijo no Osewa: Takane no Hanadarake na Meimonkou de, Gakuin Ichi no Ojousama (Seikatsu Nouryoku Kaimu) wo Kagenagara Osewa suru Koto ni Narimashita](https://myanimelist.net/anime/62876) (`62876`) | 40,339 | 21,671 | 2,469 | 151 | 6.91 | No | ? | Week 1 |
| 17 | [Koko wa Ore ni Makasete Saki ni Ike to Itte kara 10-nen ga Tattara Densetsu ni Natteita.](https://myanimelist.net/anime/62617) (`62617`) | 39,657 | 15,540 | 4,176 | 79 | 6.18 | No | ? | Week 1 |
| 18 | [Lv999 no Murabito](https://myanimelist.net/anime/62322) (`62322`) | 39,640 | 15,110 | 4,915 | 122 | 6.12 | No | ? | Week 1 |
| 19 | [Ryoumin 0-nin Start no Henkyou Ryoushu-sama](https://myanimelist.net/anime/62078) (`62078`) | 38,281 | 13,469 | 2,568 | 72 | 6.84 | No | ? | Week 1 |
| 20 | [Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru 2nd Season](https://myanimelist.net/anime/63817) (`63817`) | 37,985 | 18,694 | 828 | 127 | 7.19 | Yes | ? | Week 1 |
| 21 | [Tenkou-saki no Seiso Karen na Bishoujo ga, Mukashi Danshi to Omotte Issho ni Asonda Osananajimi Datta Ken](https://myanimelist.net/anime/56735) (`56735`) | 36,652 | 26,525 | 2,883 | 180 | 6.64 | No | ? | Week 2 |
| 22 | [Kimi ga Shinu made Koi wo Shitai](https://myanimelist.net/anime/61126) (`61126`) | 35,038 | 52,382 | 2,366 | 567 | 7.67 | No | ? | Week 2 |
| 23 | [Dogulwang](https://myanimelist.net/anime/63316) (`63316`) | 31,906 | 17,216 | 2,929 | 153 | 6.74 | No | ? | Week 2 |
| 24 | [Sayonara Lara](https://myanimelist.net/anime/58878) (`58878`) | 30,530 | 26,789 | 1,418 | 323 | 7.70 | No | ? | Week 1 |
| 25 | [Buchigire Reijou wa Houfuku wo Chikaimashita. Madousho no Chikara de Sokoku wo Tatakitsubushimasu](https://myanimelist.net/anime/62289) (`62289`) | 30,308 | 13,276 | 2,068 | 80 | 6.87 | No | ? | Week 2 |
| 26 | [Neko to Ryuu](https://myanimelist.net/anime/61048) (`61048`) | 28,829 | 16,173 | 1,571 | 165 | 7.84 | No | ? | Week 1 |
| 27 | [Heroine? Seijo? Iie, All Works Maid desu (Hokori)!](https://myanimelist.net/anime/61686) (`61686`) | 26,823 | 11,720 | 1,733 | 82 | 7.00 | No | ? | Week 1 |
| 28 | [Sekai Saikyou no Kouei: Meikyuukoku no Shinjin Tansakusha](https://myanimelist.net/anime/62435) (`62435`) | 26,629 | 11,970 | 3,920 | 39 | 5.75 | No | ? | Week 1 |
| 29 | [Oni no Hanayome](https://myanimelist.net/anime/61814) (`61814`) | 26,179 | 14,356 | 1,857 | 142 | 6.83 | No | ? | Week 1 |
| 30 | [Saikyou Degarashi Ouji no Anyaku Teii Arasoi](https://myanimelist.net/anime/56736) (`56736`) | 25,890 | 12,793 | 2,284 | 61 | 6.58 | No | ? | Week 2 |
| 31 | [Tai-Ari deshita. Ojousama wa Kakutou Game nante Shinai](https://myanimelist.net/anime/46488) (`46488`) | 24,364 | 25,710 | 1,603 | 162 | 7.51 | No | ? | Week 2 |
| 32 | [Mujikaku Seijo wa Kyou mo Muishiki ni Chikara wo Tare Nagasu](https://myanimelist.net/anime/62080) (`62080`) | 23,683 | 10,202 | 1,962 | 49 | 6.29 | No | ? | Week 1 |
| 33 | [Hanaori-san wa Tensei shitemo Kenka ga Shitai](https://myanimelist.net/anime/62535) (`62535`) | 23,070 | 16,152 | 2,223 | 94 | 7.40 | No | ? | Week 2 |
| 34 | [Nige Jouzu no Wakagimi 2nd Season](https://myanimelist.net/anime/60059) (`60059`) | 21,696 | 30,311 | 777 | 75 | 7.57 | Yes | ? | Week 3+ |
| 35 | [Tefuda ga Oome no Victoria](https://myanimelist.net/anime/62476) (`62476`) | 18,772 | 10,181 | 970 | 59 | 7.45 | No | ? | Week 2 |
| 36 | ["Kimi wo Aisuru Ki wa Nai" to Itta Jiki Koushaku-sama ga Nazeka Dekiai shitekimasu](https://myanimelist.net/anime/63537) (`63537`) | 15,555 | 8,323 | 1,162 | 52 | 6.81 | No | ? | Week 1 |
| 37 | [Reiwa no Dara-san](https://myanimelist.net/anime/63082) (`63082`) | 15,202 | 11,148 | 1,523 | 87 | 7.55 | No | ? | Week 1 |
| 38 | [World Is Dancing](https://myanimelist.net/anime/63347) (`63347`) | 14,506 | 19,912 | 1,882 | 98 | 7.27 | No | ? | Week 1 |
| 39 | [Suterare Seijo no Isekai Gohan Tabi: Kakure Skill de Camping Car wo Shoukan shimashita](https://myanimelist.net/anime/63752) (`63752`) | 13,276 | 8,144 | 1,593 | 30 | 6.42 | No | ? | Week 2 |
| 40 | [Tetsunabe no Jan!](https://myanimelist.net/anime/63100) (`63100`) | 12,334 | 6,745 | 912 | 35 | 7.63 | No | ? | Week 1 |
| 41 | [Kore Kaite Shine](https://myanimelist.net/anime/61280) (`61280`) | 11,655 | 7,873 | 846 | 100 | 8.00 | No | ? | Week 1 |
| 42 | [Hanazakari no Kimitachi e 2nd Season](https://myanimelist.net/anime/63780) (`63780`) | 10,411 | 5,696 | 390 | 54 | 7.25 | Yes | ? | Week 1 |
| 43 | [Uchi no Otouto-domo ga Sumimasen](https://myanimelist.net/anime/63061) (`63061`) | 10,160 | 7,409 | 1,291 | 34 | 7.06 | No | ? | Week 1 |
| 44 | [Ibitte Konai Gibo to Gishi](https://myanimelist.net/anime/62102) (`62102`) | 9,934 | 7,978 | 1,493 | 38 | 7.15 | No | ? | Week 2 |
| 45 | [Ushiro no Shoumen Kamui-san](https://myanimelist.net/anime/63468) (`63468`) | 9,563 | 8,911 | 944 | 62 | 6.29 | No | ? | Week 1 |
| 46 | [Grow Up Show: Himawari no Circus-dan](https://myanimelist.net/anime/62051) (`62051`) | 8,482 | 6,661 | 929 | 31 | 7.38 | No | ? | Week 1 |
| 47 | [Sora wa Akai Kawa no Hotori](https://myanimelist.net/anime/63489) (`63489`) | 7,300 | 9,214 | 2,559 | 36 | 5.69 | No | ? | Week 2 |
| 48 | [BanG Dream! Yume∞Mita](https://myanimelist.net/anime/62430) (`62430`) | 6,984 | 4,552 | 440 | 76 | 7.45 | No | ? | Week 1 |
| 49 | [Mahou Shoujo Lyrical Nanoha EXCEEDS: Gun Blaze Vengeance](https://myanimelist.net/anime/60637) (`60637`) | 6,881 | 9,321 | 724 | 45 | 6.81 | No | ? | Week 1 |
| 50 | [Kabushikigaisha Magi-Lumière 2nd Season](https://myanimelist.net/anime/60552) (`60552`) | 5,733 | 6,896 | 321 | 14 | 7.05 | Yes | ? | Week 1 |
| 51 | [Bungou Stray Dogs Wan! 2](https://myanimelist.net/anime/62883) (`62883`) | 5,246 | 6,715 | 250 | 47 | 7.23 | Yes | ? | Week 1 |
| 52 | [Let's Go Kaiki-gumi](https://myanimelist.net/anime/62683) (`62683`) | 4,773 | 4,603 | 1,210 | 23 | 6.90 | No | ? | Week 1 |
| 53 | [Iwamoto-senpai no Suisen](https://myanimelist.net/anime/63324) (`63324`) | 4,226 | 5,581 | 1,813 | 23 | 5.88 | No | ? | Week 1 |
| 54 | [Azur Lane: Bisoku Zenshin! Ni!!](https://myanimelist.net/anime/56613) (`56613`) | 3,493 | 4,952 | 220 | 25 | 6.74 | No | ? | Week 1 |
| 55 | [Perfect Addiction](https://myanimelist.net/anime/63514) (`63514`) | 2,725 | 5,330 | 385 | 34 | 6.29 | No | ? | Week 2 |
| 56 | [Mebius Dust](https://myanimelist.net/anime/63802) (`63802`) | 2,513 | 3,248 | 1,282 | 5 | 5.30 | No | ? | Week 2 |
| 57 | [Migawari Reijou wo Sukutta no wa Reikoku Mujihi na Koori no Ouji no Ai deshita](https://myanimelist.net/anime/63878) (`63878`) | 2,197 | 5,018 | 592 | 20 | 5.93 | No | ? | Week 2 |

### Explicitly Blacklisted Summer 2026 Shows (Ineligible per FAL Rules)
- **Mushoku Tensei III: Isekai Ittara Honki Dasu** (`59193`) — Watching: `192,657`, Members: `336,810`, Favs: `4,242`, Aired: `TBA`
- **Super no Ura de Yani Suu Futari** (`62076`) — Watching: `157,267`, Members: `246,107`, Favs: `2,042`, Aired: `TBA`
- **Bleach: Sennen Kessen-hen - Kashin-tan** (`60636`) — Watching: `88,782`, Members: `168,682`, Favs: `2,389`, Aired: `TBA`
- **Youjo Senki II** (`49233`) — Watching: `78,602`, Members: `269,272`, Favs: `3,916`, Aired: `TBA`
- **Grand Blue Season 3** (`62542`) — Watching: `59,751`, Members: `111,317`, Favs: `405`, Aired: `TBA`
- **Otome Game Sekai wa Mob ni Kibishii Sekai desu 2** (`54000`) — Watching: `48,490`, Members: `114,551`, Favs: `618`, Aired: `TBA`

## 2. Growth Velocity Tables (Eligible Shows)
_Legend: 🔥 = annualized weekly pace >= 5,000 PTW/wk (breakout trigger); ⭐ = >= 2,000 PTW/wk (watchlist trigger)._

### 24-Hour Growth
_Insufficient history for 24-hour growth (need snapshot >= 12h old; current span: 2184.0h across 14 snapshot(s))._

### 3-Day Growth
_Insufficient history for 3-day growth (need snapshot >= 48h old; current span: 2184.0h across 14 snapshot(s))._

### 7-Day Growth (vs. `2026-09-20T22:01:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. ⭐ | 36,876 | +2,016 | +5.78% | +2,016 | No | Week 2 |
| 2 | Tenmaku no Jaadugar | 39,465 | +788 | +2.04% | +788 | No | Week 1 |
| 3 | Nijusseiki Denki Mokuroku: Eureka Evrika | 46,040 | +579 | +1.27% | +579 | No | Week 1 |
| 4 | Reiwa no Dara-san | 11,148 | +394 | +3.66% | +394 | No | Week 1 |
| 5 | Kore Kaite Shine | 7,873 | +371 | +4.95% | +371 | No | Week 1 |
| 6 | Sayonara Lara | 26,789 | +339 | +1.28% | +339 | No | Week 1 |
| 7 | Koukaku Kidoutai (TV) | 46,041 | +261 | +0.57% | +261 | No | Week 2 |
| 8 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 16,152 | +259 | +1.63% | +259 | No | Week 2 |
| 9 | Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | 33,308 | +235 | +0.71% | +235 | No | Week 1 |
| 10 | Neko to Ryuu | 16,173 | +233 | +1.46% | +233 | No | Week 1 |
| 11 | Kimi ga Shinu made Koi wo Shitai | 52,382 | +220 | +0.42% | +220 | No | Week 2 |
| 12 | Tetsunabe no Jan! | 6,745 | +213 | +3.26% | +213 | No | Week 1 |
| 13 | Yani Neko | 46,474 | +207 | +0.45% | +207 | No | Week 1 |
| 14 | World Is Dancing | 19,912 | +206 | +1.05% | +206 | No | Week 1 |
| 15 | Tefuda ga Oome no Victoria | 10,181 | +177 | +1.77% | +177 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 34,860 | 36,876 | +2,016 | +5.78% | No | Week 2 |
| 2 | Kore Kaite Shine | 7,502 | 7,873 | +371 | +4.95% | No | Week 1 |
| 3 | Reiwa no Dara-san | 10,754 | 11,148 | +394 | +3.66% | No | Week 1 |
| 4 | Tetsunabe no Jan! | 6,532 | 6,745 | +213 | +3.26% | No | Week 1 |
| 5 | Uchi no Otouto-domo ga Sumimasen | 7,252 | 7,409 | +157 | +2.16% | No | Week 1 |
| 6 | Tenmaku no Jaadugar | 38,677 | 39,465 | +788 | +2.04% | No | Week 1 |
| 7 | Tefuda ga Oome no Victoria | 10,004 | 10,181 | +177 | +1.77% | No | Week 2 |
| 8 | Grow Up Show: Himawari no Circus-dan | 6,551 | 6,661 | +110 | +1.68% | No | Week 1 |
| 9 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 15,893 | 16,152 | +259 | +1.63% | No | Week 2 |
| 10 | Neko to Ryuu | 15,940 | 16,173 | +233 | +1.46% | No | Week 1 |
| 11 | Ushiro no Shoumen Kamui-san | 8,784 | 8,911 | +127 | +1.45% | No | Week 1 |
| 12 | Sayonara Lara | 26,450 | 26,789 | +339 | +1.28% | No | Week 1 |
| 13 | Let's Go Kaiki-gumi | 4,545 | 4,603 | +58 | +1.28% | No | Week 1 |
| 14 | Nijusseiki Denki Mokuroku: Eureka Evrika | 45,461 | 46,040 | +579 | +1.27% | No | Week 1 |
| 15 | Ibitte Konai Gibo to Gishi | 7,882 | 7,978 | +96 | +1.22% | No | Week 2 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 1,063 | +632 | +146.64% | 36,876 | No | Week 2 |
| 2 | Yani Neko | 825 | +119 | +16.86% | 46,474 | No | Week 1 |
| 3 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 531 | +72 | +15.69% | 31,535 | No | Week 2 |
| 4 | Seihantai na Kimi to Boku 2nd Season | 587 | +40 | +7.31% | 41,557 | Yes | Week 1 |
| 5 | Kore Kaite Shine | 100 | +38 | +61.29% | 7,873 | No | Week 1 |
| 6 | Sayonara Lara | 323 | +32 | +11.00% | 26,789 | No | Week 1 |
| 7 | Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 3rd Season | 395 | +28 | +7.63% | 31,493 | Yes | Week 1 |
| 8 | Reiwa no Dara-san | 87 | +24 | +38.10% | 11,148 | No | Week 1 |
| 9 | Nijusseiki Denki Mokuroku: Eureka Evrika | 431 | +23 | +5.64% | 46,040 | No | Week 1 |
| 10 | Otome Kaijuu Caraméliser | 232 | +20 | +9.43% | 24,258 | No | Week 1 |
| 11 | Tenmaku no Jaadugar | 667 | +19 | +2.93% | 39,465 | No | Week 1 |
| 12 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 94 | +18 | +23.68% | 16,152 | No | Week 2 |
| 13 | Clevatess II: Majuu no Ou to Itsuwari no Yuusha Denshou | 233 | +16 | +7.37% | 37,695 | Yes | Week 2 |
| 14 | Neko to Ryuu | 165 | +16 | +10.74% | 16,173 | No | Week 1 |
| 15 | Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | 321 | +15 | +4.90% | 33,308 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 431 | 1,063 | +632 | +146.64% | No | Week 2 |
| 2 | Kore Kaite Shine | 62 | 100 | +38 | +61.29% | No | Week 1 |
| 3 | Reiwa no Dara-san | 63 | 87 | +24 | +38.10% | No | Week 1 |
| 4 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 76 | 94 | +18 | +23.68% | No | Week 2 |
| 5 | Yani Neko | 706 | 825 | +119 | +16.86% | No | Week 1 |
| 6 | Tetsunabe no Jan! | 30 | 35 | +5 | +16.67% | No | Week 1 |
| 7 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 459 | 531 | +72 | +15.69% | No | Week 2 |
| 8 | "Kimi wo Aisuru Ki wa Nai" to Itta Jiki Koushaku-sama ga Nazeka Dekiai shitekimasu | 45 | 52 | +7 | +15.56% | No | Week 1 |
| 9 | World Is Dancing | 85 | 98 | +13 | +15.29% | No | Week 1 |
| 10 | Ibitte Konai Gibo to Gishi | 33 | 38 | +5 | +15.15% | No | Week 2 |
| 11 | Let's Go Kaiki-gumi | 20 | 23 | +3 | +15.00% | No | Week 1 |
| 12 | Ryoumin 0-nin Start no Henkyou Ryoushu-sama | 64 | 72 | +8 | +12.50% | No | Week 1 |
| 13 | Sayonara Lara | 291 | 323 | +32 | +11.00% | No | Week 1 |
| 14 | Neko to Ryuu | 149 | 165 | +16 | +10.74% | No | Week 1 |
| 15 | Grow Up Show: Himawari no Circus-dan | 28 | 31 | +3 | +10.71% | No | Week 1 |

### 14-Day Growth (vs. `2026-09-13T22:01:00Z`, Δ `336.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 36,876 | +2,930 | +8.63% | +1,465 | No | Week 2 |
| 2 | Tenmaku no Jaadugar | 39,465 | +1,689 | +4.47% | +844 | No | Week 1 |
| 3 | Nijusseiki Denki Mokuroku: Eureka Evrika | 46,040 | +1,384 | +3.10% | +692 | No | Week 1 |
| 4 | Sayonara Lara | 26,789 | +1,141 | +4.45% | +570 | No | Week 1 |
| 5 | Yani Neko | 46,474 | +930 | +2.04% | +465 | No | Week 1 |
| 6 | Reiwa no Dara-san | 11,148 | +833 | +8.08% | +416 | No | Week 1 |
| 7 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 31,535 | +720 | +2.34% | +360 | No | Week 2 |
| 8 | Kore Kaite Shine | 7,873 | +638 | +8.82% | +319 | No | Week 1 |
| 9 | Kimi ga Shinu made Koi wo Shitai | 52,382 | +591 | +1.14% | +296 | No | Week 2 |
| 10 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 16,152 | +546 | +3.50% | +273 | No | Week 2 |
| 11 | Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | 33,308 | +541 | +1.65% | +270 | No | Week 1 |
| 12 | World Is Dancing | 19,912 | +459 | +2.36% | +230 | No | Week 1 |
| 13 | Koukaku Kidoutai (TV) | 46,041 | +422 | +0.93% | +211 | No | Week 2 |
| 14 | Tetsunabe no Jan! | 6,745 | +421 | +6.66% | +210 | No | Week 1 |
| 15 | Tai-Ari deshita. Ojousama wa Kakutou Game nante Shinai | 25,710 | +419 | +1.66% | +210 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Kore Kaite Shine | 7,235 | 7,873 | +638 | +8.82% | No | Week 1 |
| 2 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 33,946 | 36,876 | +2,930 | +8.63% | No | Week 2 |
| 3 | Reiwa no Dara-san | 10,315 | 11,148 | +833 | +8.08% | No | Week 1 |
| 4 | Tetsunabe no Jan! | 6,324 | 6,745 | +421 | +6.66% | No | Week 1 |
| 5 | Uchi no Otouto-domo ga Sumimasen | 7,002 | 7,409 | +407 | +5.81% | No | Week 1 |
| 6 | Tenmaku no Jaadugar | 37,776 | 39,465 | +1,689 | +4.47% | No | Week 1 |
| 7 | Sayonara Lara | 25,648 | 26,789 | +1,141 | +4.45% | No | Week 1 |
| 8 | Grow Up Show: Himawari no Circus-dan | 6,421 | 6,661 | +240 | +3.74% | No | Week 1 |
| 9 | Ushiro no Shoumen Kamui-san | 8,594 | 8,911 | +317 | +3.69% | No | Week 1 |
| 10 | Let's Go Kaiki-gumi | 4,441 | 4,603 | +162 | +3.65% | No | Week 1 |
| 11 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 15,606 | 16,152 | +546 | +3.50% | No | Week 2 |
| 12 | Tefuda ga Oome no Victoria | 9,839 | 10,181 | +342 | +3.48% | No | Week 2 |
| 13 | Ibitte Konai Gibo to Gishi | 7,731 | 7,978 | +247 | +3.19% | No | Week 2 |
| 14 | Nijusseiki Denki Mokuroku: Eureka Evrika | 44,656 | 46,040 | +1,384 | +3.10% | No | Week 1 |
| 15 | Perfect Addiction | 5,201 | 5,330 | +129 | +2.48% | No | Week 2 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 1,063 | +674 | +173.26% | 36,876 | No | Week 2 |
| 2 | Yani Neko | 825 | +164 | +24.81% | 46,474 | No | Week 1 |
| 3 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 531 | +147 | +38.28% | 31,535 | No | Week 2 |
| 4 | Seihantai na Kimi to Boku 2nd Season | 587 | +96 | +19.55% | 41,557 | Yes | Week 1 |
| 5 | Sayonara Lara | 323 | +92 | +39.83% | 26,789 | No | Week 1 |
| 6 | Tenmaku no Jaadugar | 667 | +82 | +14.02% | 39,465 | No | Week 1 |
| 7 | Otome Kaijuu Caraméliser | 232 | +66 | +39.76% | 24,258 | No | Week 1 |
| 8 | Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 3rd Season | 395 | +52 | +15.16% | 31,493 | Yes | Week 1 |
| 9 | Kore Kaite Shine | 100 | +47 | +88.68% | 7,873 | No | Week 1 |
| 10 | Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | 321 | +38 | +13.43% | 33,308 | No | Week 1 |
| 11 | Nijusseiki Denki Mokuroku: Eureka Evrika | 431 | +37 | +9.39% | 46,040 | No | Week 1 |
| 12 | Neko to Ryuu | 165 | +32 | +24.06% | 16,173 | No | Week 1 |
| 13 | Kimi ga Shinu made Koi wo Shitai | 567 | +30 | +5.59% | 52,382 | No | Week 2 |
| 14 | Black Torch | 289 | +30 | +11.58% | 39,361 | No | Week 1 |
| 15 | Reiwa no Dara-san | 87 | +29 | +50.00% | 11,148 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 389 | 1,063 | +674 | +173.26% | No | Week 2 |
| 2 | Kore Kaite Shine | 53 | 100 | +47 | +88.68% | No | Week 1 |
| 3 | Tetsunabe no Jan! | 23 | 35 | +12 | +52.17% | No | Week 1 |
| 4 | Reiwa no Dara-san | 58 | 87 | +29 | +50.00% | No | Week 1 |
| 5 | Sayonara Lara | 231 | 323 | +92 | +39.83% | No | Week 1 |
| 6 | Otome Kaijuu Caraméliser | 166 | 232 | +66 | +39.76% | No | Week 1 |
| 7 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 384 | 531 | +147 | +38.28% | No | Week 2 |
| 8 | Ryoumin 0-nin Start no Henkyou Ryoushu-sama | 56 | 72 | +16 | +28.57% | No | Week 1 |
| 9 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 74 | 94 | +20 | +27.03% | No | Week 2 |
| 10 | Yani Neko | 661 | 825 | +164 | +24.81% | No | Week 1 |
| 11 | Neko to Ryuu | 133 | 165 | +32 | +24.06% | No | Week 1 |
| 12 | Grow Up Show: Himawari no Circus-dan | 25 | 31 | +6 | +24.00% | No | Week 1 |
| 13 | "Kimi wo Aisuru Ki wa Nai" to Itta Jiki Koushaku-sama ga Nazeka Dekiai shitekimasu | 42 | 52 | +10 | +23.81% | No | Week 1 |
| 14 | Mahou Shoujo Lyrical Nanoha EXCEEDS: Gun Blaze Vengeance | 37 | 45 | +8 | +21.62% | No | Week 1 |
| 15 | World Is Dancing | 81 | 98 | +17 | +20.99% | No | Week 1 |

### Cumulative Growth Since First Snapshot (91.0 days) (vs. `2026-06-28T22:01:00Z`, Δ `2184.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Yani Neko | 46,474 | +18,831 | +68.12% | +1,449 | No | Week 1 |
| 2 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 36,876 | +18,622 | +102.02% | +1,432 | No | Week 2 |
| 3 | Tenmaku no Jaadugar | 39,465 | +15,380 | +63.86% | +1,183 | No | Week 1 |
| 4 | Sayonara Lara | 26,789 | +10,903 | +68.63% | +839 | No | Week 1 |
| 5 | Nijusseiki Denki Mokuroku: Eureka Evrika | 46,040 | +10,750 | +30.46% | +827 | No | Week 1 |
| 6 | Otome Kaijuu Caraméliser | 24,258 | +7,780 | +47.21% | +598 | No | Week 1 |
| 7 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 31,535 | +7,747 | +32.57% | +596 | No | Week 2 |
| 8 | Tenkou-saki no Seiso Karen na Bishoujo ga, Mukashi Danshi to Omotte Issho ni Asonda Osananajimi Datta Ken | 26,525 | +7,050 | +36.20% | +542 | No | Week 2 |
| 9 | Black Torch | 39,361 | +5,810 | +17.32% | +447 | No | Week 1 |
| 10 | Ushiro no Shoumen Kamui-san | 8,911 | +5,462 | +158.36% | +420 | No | Week 1 |
| 11 | Reiwa no Dara-san | 11,148 | +5,207 | +87.65% | +401 | No | Week 1 |
| 12 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 16,152 | +5,154 | +46.86% | +396 | No | Week 2 |
| 13 | Neko to Ryuu | 16,173 | +5,052 | +45.43% | +389 | No | Week 1 |
| 14 | Rakudai Kenja no Gakuin Musou: Nidome no Tensei, S-Rank Cheat Majutsushi Boukenroku | 17,309 | +4,999 | +40.61% | +385 | No | Week 1 |
| 15 | Koukaku Kidoutai (TV) | 46,041 | +4,952 | +12.05% | +381 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ushiro no Shoumen Kamui-san | 3,449 | 8,911 | +5,462 | +158.36% | No | Week 1 |
| 2 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 18,254 | 36,876 | +18,622 | +102.02% | No | Week 2 |
| 3 | Reiwa no Dara-san | 5,941 | 11,148 | +5,207 | +87.65% | No | Week 1 |
| 4 | Sayonara Lara | 15,886 | 26,789 | +10,903 | +68.63% | No | Week 1 |
| 5 | Yani Neko | 27,643 | 46,474 | +18,831 | +68.12% | No | Week 1 |
| 6 | Kore Kaite Shine | 4,701 | 7,873 | +3,172 | +67.48% | No | Week 1 |
| 7 | Tenmaku no Jaadugar | 24,085 | 39,465 | +15,380 | +63.86% | No | Week 1 |
| 8 | Tetsunabe no Jan! | 4,256 | 6,745 | +2,489 | +58.48% | No | Week 1 |
| 9 | Otome Kaijuu Caraméliser | 16,478 | 24,258 | +7,780 | +47.21% | No | Week 1 |
| 10 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 10,998 | 16,152 | +5,154 | +46.86% | No | Week 2 |
| 11 | Neko to Ryuu | 11,121 | 16,173 | +5,052 | +45.43% | No | Week 1 |
| 12 | Grow Up Show: Himawari no Circus-dan | 4,621 | 6,661 | +2,040 | +44.15% | No | Week 1 |
| 13 | Oni no Hanayome | 10,008 | 14,356 | +4,348 | +43.45% | No | Week 1 |
| 14 | Perfect Addiction | 3,788 | 5,330 | +1,542 | +40.71% | No | Week 2 |
| 15 | Rakudai Kenja no Gakuin Musou: Nidome no Tensei, S-Rank Cheat Majutsushi Boukenroku | 12,310 | 17,309 | +4,999 | +40.61% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 1,063 | +1,012 | +1984.31% | 36,876 | No | Week 2 |
| 2 | Yani Neko | 825 | +738 | +848.28% | 46,474 | No | Week 1 |
| 3 | Tenmaku no Jaadugar | 667 | +606 | +993.44% | 39,465 | No | Week 1 |
| 4 | Seihantai na Kimi to Boku 2nd Season | 587 | +510 | +662.34% | 41,557 | Yes | Week 1 |
| 5 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 531 | +474 | +831.58% | 31,535 | No | Week 2 |
| 6 | Nijusseiki Denki Mokuroku: Eureka Evrika | 431 | +333 | +339.80% | 46,040 | No | Week 1 |
| 7 | Koukaku Kidoutai (TV) | 412 | +309 | +300.00% | 46,041 | No | Week 2 |
| 8 | Sayonara Lara | 323 | +299 | +1245.83% | 26,789 | No | Week 1 |
| 9 | Kimi ga Shinu made Koi wo Shitai | 567 | +278 | +96.19% | 52,382 | No | Week 2 |
| 10 | Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 3rd Season | 395 | +230 | +139.39% | 31,493 | Yes | Week 1 |
| 11 | Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | 321 | +220 | +217.82% | 33,308 | No | Week 1 |
| 12 | Otome Kaijuu Caraméliser | 232 | +197 | +562.86% | 24,258 | No | Week 1 |
| 13 | Black Torch | 289 | +182 | +170.09% | 39,361 | No | Week 1 |
| 14 | Neko to Ryuu | 165 | +138 | +511.11% | 16,173 | No | Week 1 |
| 15 | Clevatess II: Majuu no Ou to Itsuwari no Yuusha Denshou | 233 | +134 | +135.35% | 37,695 | Yes | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 51 | 1,063 | +1,012 | +1984.31% | No | Week 2 |
| 2 | Sayonara Lara | 24 | 323 | +299 | +1245.83% | No | Week 1 |
| 3 | Tenmaku no Jaadugar | 61 | 667 | +606 | +993.44% | No | Week 1 |
| 4 | Yani Neko | 87 | 825 | +738 | +848.28% | No | Week 1 |
| 5 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 57 | 531 | +474 | +831.58% | No | Week 2 |
| 6 | Seihantai na Kimi to Boku 2nd Season | 77 | 587 | +510 | +662.34% | Yes | Week 1 |
| 7 | Otome Kaijuu Caraméliser | 35 | 232 | +197 | +562.86% | No | Week 1 |
| 8 | Neko to Ryuu | 27 | 165 | +138 | +511.11% | No | Week 1 |
| 9 | Oni no Hanayome | 26 | 142 | +116 | +446.15% | No | Week 1 |
| 10 | Nijusseiki Denki Mokuroku: Eureka Evrika | 98 | 431 | +333 | +339.80% | No | Week 1 |
| 11 | Koukaku Kidoutai (TV) | 103 | 412 | +309 | +300.00% | No | Week 2 |
| 12 | Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | 101 | 321 | +220 | +217.82% | No | Week 1 |
| 13 | Tai-Ari deshita. Ojousama wa Kakutou Game nante Shinai | 51 | 162 | +111 | +217.65% | No | Week 2 |
| 14 | Tenkou-saki no Seiso Karen na Bishoujo ga, Mukashi Danshi to Omotte Issho ni Asonda Osananajimi Datta Ken | 58 | 180 | +122 | +210.34% | No | Week 2 |
| 15 | World Is Dancing | 32 | 98 | +66 | +206.25% | No | Week 1 |

### Since Prior Snapshot (168.0h) (vs. `2026-09-20T22:01:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. ⭐ | 36,876 | +2,016 | +5.78% | +2,016 | No | Week 2 |
| 2 | Tenmaku no Jaadugar | 39,465 | +788 | +2.04% | +788 | No | Week 1 |
| 3 | Nijusseiki Denki Mokuroku: Eureka Evrika | 46,040 | +579 | +1.27% | +579 | No | Week 1 |
| 4 | Reiwa no Dara-san | 11,148 | +394 | +3.66% | +394 | No | Week 1 |
| 5 | Kore Kaite Shine | 7,873 | +371 | +4.95% | +371 | No | Week 1 |
| 6 | Sayonara Lara | 26,789 | +339 | +1.28% | +339 | No | Week 1 |
| 7 | Koukaku Kidoutai (TV) | 46,041 | +261 | +0.57% | +261 | No | Week 2 |
| 8 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 16,152 | +259 | +1.63% | +259 | No | Week 2 |
| 9 | Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | 33,308 | +235 | +0.71% | +235 | No | Week 1 |
| 10 | Neko to Ryuu | 16,173 | +233 | +1.46% | +233 | No | Week 1 |
| 11 | Kimi ga Shinu made Koi wo Shitai | 52,382 | +220 | +0.42% | +220 | No | Week 2 |
| 12 | Tetsunabe no Jan! | 6,745 | +213 | +3.26% | +213 | No | Week 1 |
| 13 | Yani Neko | 46,474 | +207 | +0.45% | +207 | No | Week 1 |
| 14 | World Is Dancing | 19,912 | +206 | +1.05% | +206 | No | Week 1 |
| 15 | Tefuda ga Oome no Victoria | 10,181 | +177 | +1.77% | +177 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 34,860 | 36,876 | +2,016 | +5.78% | No | Week 2 |
| 2 | Kore Kaite Shine | 7,502 | 7,873 | +371 | +4.95% | No | Week 1 |
| 3 | Reiwa no Dara-san | 10,754 | 11,148 | +394 | +3.66% | No | Week 1 |
| 4 | Tetsunabe no Jan! | 6,532 | 6,745 | +213 | +3.26% | No | Week 1 |
| 5 | Uchi no Otouto-domo ga Sumimasen | 7,252 | 7,409 | +157 | +2.16% | No | Week 1 |
| 6 | Tenmaku no Jaadugar | 38,677 | 39,465 | +788 | +2.04% | No | Week 1 |
| 7 | Tefuda ga Oome no Victoria | 10,004 | 10,181 | +177 | +1.77% | No | Week 2 |
| 8 | Grow Up Show: Himawari no Circus-dan | 6,551 | 6,661 | +110 | +1.68% | No | Week 1 |
| 9 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 15,893 | 16,152 | +259 | +1.63% | No | Week 2 |
| 10 | Neko to Ryuu | 15,940 | 16,173 | +233 | +1.46% | No | Week 1 |
| 11 | Ushiro no Shoumen Kamui-san | 8,784 | 8,911 | +127 | +1.45% | No | Week 1 |
| 12 | Sayonara Lara | 26,450 | 26,789 | +339 | +1.28% | No | Week 1 |
| 13 | Let's Go Kaiki-gumi | 4,545 | 4,603 | +58 | +1.28% | No | Week 1 |
| 14 | Nijusseiki Denki Mokuroku: Eureka Evrika | 45,461 | 46,040 | +579 | +1.27% | No | Week 1 |
| 15 | Ibitte Konai Gibo to Gishi | 7,882 | 7,978 | +96 | +1.22% | No | Week 2 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 1,063 | +632 | +146.64% | 36,876 | No | Week 2 |
| 2 | Yani Neko | 825 | +119 | +16.86% | 46,474 | No | Week 1 |
| 3 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 531 | +72 | +15.69% | 31,535 | No | Week 2 |
| 4 | Seihantai na Kimi to Boku 2nd Season | 587 | +40 | +7.31% | 41,557 | Yes | Week 1 |
| 5 | Kore Kaite Shine | 100 | +38 | +61.29% | 7,873 | No | Week 1 |
| 6 | Sayonara Lara | 323 | +32 | +11.00% | 26,789 | No | Week 1 |
| 7 | Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 3rd Season | 395 | +28 | +7.63% | 31,493 | Yes | Week 1 |
| 8 | Reiwa no Dara-san | 87 | +24 | +38.10% | 11,148 | No | Week 1 |
| 9 | Nijusseiki Denki Mokuroku: Eureka Evrika | 431 | +23 | +5.64% | 46,040 | No | Week 1 |
| 10 | Otome Kaijuu Caraméliser | 232 | +20 | +9.43% | 24,258 | No | Week 1 |
| 11 | Tenmaku no Jaadugar | 667 | +19 | +2.93% | 39,465 | No | Week 1 |
| 12 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 94 | +18 | +23.68% | 16,152 | No | Week 2 |
| 13 | Clevatess II: Majuu no Ou to Itsuwari no Yuusha Denshou | 233 | +16 | +7.37% | 37,695 | Yes | Week 2 |
| 14 | Neko to Ryuu | 165 | +16 | +10.74% | 16,173 | No | Week 1 |
| 15 | Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | 321 | +15 | +4.90% | 33,308 | No | Week 1 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | 431 | 1,063 | +632 | +146.64% | No | Week 2 |
| 2 | Kore Kaite Shine | 62 | 100 | +38 | +61.29% | No | Week 1 |
| 3 | Reiwa no Dara-san | 63 | 87 | +24 | +38.10% | No | Week 1 |
| 4 | Hanaori-san wa Tensei shitemo Kenka ga Shitai | 76 | 94 | +18 | +23.68% | No | Week 2 |
| 5 | Yani Neko | 706 | 825 | +119 | +16.86% | No | Week 1 |
| 6 | Tetsunabe no Jan! | 30 | 35 | +5 | +16.67% | No | Week 1 |
| 7 | Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | 459 | 531 | +72 | +15.69% | No | Week 2 |
| 8 | "Kimi wo Aisuru Ki wa Nai" to Itta Jiki Koushaku-sama ga Nazeka Dekiai shitekimasu | 45 | 52 | +7 | +15.56% | No | Week 1 |
| 9 | World Is Dancing | 85 | 98 | +13 | +15.29% | No | Week 1 |
| 10 | Ibitte Konai Gibo to Gishi | 33 | 38 | +5 | +15.15% | No | Week 2 |
| 11 | Let's Go Kaiki-gumi | 20 | 23 | +3 | +15.00% | No | Week 1 |
| 12 | Ryoumin 0-nin Start no Henkyou Ryoushu-sama | 64 | 72 | +8 | +12.50% | No | Week 1 |
| 13 | Sayonara Lara | 291 | 323 | +32 | +11.00% | No | Week 1 |
| 14 | Neko to Ryuu | 149 | 165 | +16 | +10.74% | No | Week 1 |
| 15 | Grow Up Show: Himawari no Circus-dan | 28 | 31 | +3 | +10.71% | No | Week 1 |

## 3. Premiere Week Breakdown (Eligible Shows)
_Boundaries: **Week 1** `<= 2026-07-12`, **Week 2** `<= 2026-07-19`, **Week 3+** `> 2026-07-19` (after `2026-08-09` = Week 5 DQ risk), **TBA** = exact day unconfirmed._

### Week 1 (37 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Yani Neko | TBA | 46,474 | 825 | ? | No | TBA |
| Seihantai na Kimi to Boku 2nd Season | TBA | 41,557 | 587 | ? | Yes | TBA |
| Black Torch | TBA | 39,361 | 289 | ? | No | TBA |
| Tsuihou sareta Tensei Juukishi wa Game Chishiki de Musou suru | TBA | 33,308 | 321 | ? | No | TBA |
| Rakudai Kenja no Gakuin Musou: Nidome no Tensei, S-Rank Cheat Majutsushi Boukenroku | TBA | 17,309 | 151 | ? | No | TBA |
| Kimi no Koto ga Daidaidaidaidaisuki na 100-nin no Kanojo 3rd Season | TBA | 31,493 | 395 | ? | Yes | TBA |
| Tenmaku no Jaadugar | TBA | 39,465 | 667 | ? | No | TBA |
| Gaikotsu Kishi-sama, Tadaima Isekai e Odekakechuu II | TBA | 43,779 | 261 | ? | Yes | TBA |
| Nijusseiki Denki Mokuroku: Eureka Evrika | TBA | 46,040 | 431 | ? | No | TBA |
| Otome Kaijuu Caraméliser | TBA | 24,258 | 232 | ? | No | TBA |
| Saijo no Osewa: Takane no Hanadarake na Meimonkou de, Gakuin Ichi no Ojousama (Seikatsu Nouryoku Kaimu) wo Kagenagara Osewa suru Koto ni Narimashita | TBA | 21,671 | 151 | ? | No | TBA |
| Koko wa Ore ni Makasete Saki ni Ike to Itte kara 10-nen ga Tattara Densetsu ni Natteita. | TBA | 15,540 | 79 | ? | No | TBA |
| Lv999 no Murabito | TBA | 15,110 | 122 | ? | No | TBA |
| Ryoumin 0-nin Start no Henkyou Ryoushu-sama | TBA | 13,469 | 72 | ? | No | TBA |
| Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru 2nd Season | TBA | 18,694 | 127 | ? | Yes | TBA |
| Sayonara Lara | TBA | 26,789 | 323 | ? | No | TBA |
| Neko to Ryuu | TBA | 16,173 | 165 | ? | No | TBA |
| Heroine? Seijo? Iie, All Works Maid desu (Hokori)! | TBA | 11,720 | 82 | ? | No | TBA |
| Sekai Saikyou no Kouei: Meikyuukoku no Shinjin Tansakusha | TBA | 11,970 | 39 | ? | No | TBA |
| Oni no Hanayome | TBA | 14,356 | 142 | ? | No | TBA |
| Mujikaku Seijo wa Kyou mo Muishiki ni Chikara wo Tare Nagasu | TBA | 10,202 | 49 | ? | No | TBA |
| "Kimi wo Aisuru Ki wa Nai" to Itta Jiki Koushaku-sama ga Nazeka Dekiai shitekimasu | TBA | 8,323 | 52 | ? | No | TBA |
| Reiwa no Dara-san | TBA | 11,148 | 87 | ? | No | TBA |
| World Is Dancing | TBA | 19,912 | 98 | ? | No | TBA |
| Tetsunabe no Jan! | TBA | 6,745 | 35 | ? | No | TBA |
| Kore Kaite Shine | TBA | 7,873 | 100 | ? | No | TBA |
| Hanazakari no Kimitachi e 2nd Season | TBA | 5,696 | 54 | ? | Yes | TBA |
| Uchi no Otouto-domo ga Sumimasen | TBA | 7,409 | 34 | ? | No | TBA |
| Ushiro no Shoumen Kamui-san | TBA | 8,911 | 62 | ? | No | TBA |
| Grow Up Show: Himawari no Circus-dan | TBA | 6,661 | 31 | ? | No | TBA |
| BanG Dream! Yume∞Mita | TBA | 4,552 | 76 | ? | No | TBA |
| Mahou Shoujo Lyrical Nanoha EXCEEDS: Gun Blaze Vengeance | TBA | 9,321 | 45 | ? | No | TBA |
| Kabushikigaisha Magi-Lumière 2nd Season | TBA | 6,896 | 14 | ? | Yes | TBA |
| Bungou Stray Dogs Wan! 2 | TBA | 6,715 | 47 | ? | Yes | TBA |
| Let's Go Kaiki-gumi | TBA | 4,603 | 23 | ? | No | TBA |
| Iwamoto-senpai no Suisen | TBA | 5,581 | 23 | ? | No | TBA |
| Azur Lane: Bisoku Zenshin! Ni!! | TBA | 4,952 | 25 | ? | No | TBA |

### Week 2 (19 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Futsutsuka na Akujo dewa Gozaimasu ga: Suuguu Chouso Torikae Den | TBA | 31,535 | 531 | ? | No | TBA |
| Toumei na Yoru ni Kakeru Kimi to, Me ni Mienai Koi wo Shita. | TBA | 36,876 | 1,063 | ? | No | TBA |
| Clevatess II: Majuu no Ou to Itsuwari no Yuusha Denshou | TBA | 37,695 | 233 | ? | Yes | TBA |
| Koukaku Kidoutai (TV) | TBA | 46,041 | 412 | ? | No | TBA |
| Katainaka no Ossan, Kensei ni Naru II | TBA | 33,887 | 137 | ? | Yes | TBA |
| Tenkou-saki no Seiso Karen na Bishoujo ga, Mukashi Danshi to Omotte Issho ni Asonda Osananajimi Datta Ken | TBA | 26,525 | 180 | ? | No | TBA |
| Kimi ga Shinu made Koi wo Shitai | TBA | 52,382 | 567 | ? | No | TBA |
| Dogulwang | TBA | 17,216 | 153 | ? | No | TBA |
| Buchigire Reijou wa Houfuku wo Chikaimashita. Madousho no Chikara de Sokoku wo Tatakitsubushimasu | TBA | 13,276 | 80 | ? | No | TBA |
| Saikyou Degarashi Ouji no Anyaku Teii Arasoi | TBA | 12,793 | 61 | ? | No | TBA |
| Tai-Ari deshita. Ojousama wa Kakutou Game nante Shinai | TBA | 25,710 | 162 | ? | No | TBA |
| Hanaori-san wa Tensei shitemo Kenka ga Shitai | TBA | 16,152 | 94 | ? | No | TBA |
| Tefuda ga Oome no Victoria | TBA | 10,181 | 59 | ? | No | TBA |
| Suterare Seijo no Isekai Gohan Tabi: Kakure Skill de Camping Car wo Shoukan shimashita | TBA | 8,144 | 30 | ? | No | TBA |
| Ibitte Konai Gibo to Gishi | TBA | 7,978 | 38 | ? | No | TBA |
| Sora wa Akai Kawa no Hotori | TBA | 9,214 | 36 | ? | No | TBA |
| Perfect Addiction | TBA | 5,330 | 34 | ? | No | TBA |
| Mebius Dust | TBA | 3,248 | 5 | ? | No | TBA |
| Migawari Reijou wo Sukutta no wa Reikoku Mujihi na Koori no Ouji no Ai deshita | TBA | 5,018 | 20 | ? | No | TBA |

### Week 3+ (1 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Nige Jouzu no Wakagimi 2nd Season | TBA | 30,311 | 75 | ? | Yes | TBA |

### TBA (0 eligible shows)
_None currently scheduled in this bucket._

## 5. New & Changed Entries Since Previous Snapshot
_No new shows, removed entries, episode updates, premiere date changes, or eligibility changes since the previous snapshot._

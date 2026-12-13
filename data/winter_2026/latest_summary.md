# Winter 2026 FAL (FakeFAL) — Retrospective Season Summary

## Snapshot Overview
- **Season Folder:** `data/winter_2026/` (`retrospective_sheet` | status: `ended`)
- **Source Archive:** [Shared FAL Spreadsheet](https://docs.google.com/spreadsheets/d/18-kYRFaghDM37EmVXYVzjCD0JKfIaN5qrnCmjFeRrI0) | Participants: `38` | Ace Cap: **`45,000`**
- **Latest Snapshot (UTC):** `2026-03-29T22:03:00Z`
- **Longitudinal History Preserved:** `14` total snapshots across `14` UTC day(s) (`2025-12-28T22:01:00Z` → `2026-03-29T22:03:00Z`, span `91.00` days / `2184.0` hours)
- **Tracked Winter 2026 Entries:** `50` total (`46` eligible, `0` borderline/verify, `4` blacklisted, `0` other ineligible)
- **Season Window (UTC):** `2025-12-28T22:00:00Z` → `2026-03-29T22:00:00Z` | Ace Cap = **`45,000`** Watching+Completed.
- **Full Longitudinal Datasets:** [`shows.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2026/shows.csv) (metadata) | [`history.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2026/history.csv) (slim append-only snapshots) | [`daily_growth.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2026/daily_growth.csv) (daily time-series) | [`fal_weekly.csv`](https://raw.githubusercontent.com/CubeJerry/fal_team_planning/main/data/winter_2026/fal_weekly.csv) (weekly FAL points & discussion). Query arbitrary dates via `python scripts/query_history.py --season winter_2026 --days-ago 5`.

## 1. Leaderboard — FAL Eligible Shows (Ranked by Watching + Completed)

| # | Title (MAL ID) | Watching (W+C) | PTW | Dropped | Favs | Score | Seq? | Eps | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :---: | :---: | :---: |
| 1 | [Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku](https://myanimelist.net/anime/56009) (`56009`) | 176,409 | 75,574 | 6,269 | 1,306 | 8.19 | No | ? | Week 1 |
| 2 | [Seihantai na Kimi to Boku](https://myanimelist.net/anime/60371) (`60371`) | 90,011 | 48,060 | 2,094 | 869 | 8.34 | No | ? | Week 2 |
| 3 | [Yuusha Party wo Oidasareta Kiyoubinbou](https://myanimelist.net/anime/61128) (`61128`) | 80,430 | 22,252 | 3,331 | 270 | 6.64 | No | ? | Week 1 |
| 4 | [Fate/strange Fake](https://myanimelist.net/anime/55830) (`55830`) | 77,259 | 69,944 | 1,121 | 929 | 8.45 | No | ? | Week 1 |
| 5 | [Enen no Shouboutai: San no Shou Part 2](https://myanimelist.net/anime/59229) (`59229`) | 77,185 | 82,674 | 728 | 453 | 8.06 | Yes | ? | Week 2 |
| 6 | [Shibou Yuugi de Meshi wo Kuu.](https://myanimelist.net/anime/59711) (`59711`) | 51,772 | 32,671 | 4,443 | 417 | 7.23 | No | ? | Week 2 |
| 7 | [Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru](https://myanimelist.net/anime/60692) (`60692`) | 48,811 | 14,528 | 3,550 | 149 | 6.67 | No | ? | Week 2 |
| 8 | [Okiraku Ryoushu no Tanoshii Ryouchi Bouei: Seisankei Majutsu de Na mo Naki Mura wo Saikyou no Jousai Toshi ni](https://myanimelist.net/anime/61549) (`61549`) | 48,052 | 12,653 | 1,546 | 118 | 6.80 | No | ? | Week 2 |
| 9 | [Tamon-kun Ima Docchi!?](https://myanimelist.net/anime/59047) (`59047`) | 46,893 | 26,682 | 2,067 | 1,049 | 7.94 | No | ? | Week 1 |
| 10 | [Majutsushi Kunon wa Mieteiru](https://myanimelist.net/anime/60810) (`60810`) | 43,793 | 13,811 | 3,081 | 103 | 6.57 | No | ? | Week 1 |
| 11 | [Vigilante: Boku no Hero Academia Illegals 2nd Season](https://myanimelist.net/anime/61942) (`61942`) | 43,770 | 33,698 | 1,084 | 104 | 7.36 | Yes | ? | Week 2 |
| 12 | [Ikoku Nikki](https://myanimelist.net/anime/58788) (`58788`) | 43,282 | 40,581 | 1,004 | 973 | 8.83 | No | ? | Week 1 |
| 13 | [Mato Seihei no Slave 2](https://myanimelist.net/anime/58505) (`58505`) | 43,236 | 45,358 | 997 | 641 | 7.45 | Yes | ? | Week 2 |
| 14 | [Yuusha Party ni Kawaii Ko ga Ita node, Kokuhaku shitemita.](https://myanimelist.net/anime/61983) (`61983`) | 42,813 | 23,562 | 5,271 | 196 | 6.20 | No | ? | Week 2 |
| 15 | [Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru](https://myanimelist.net/anime/60460) (`60460`) | 39,768 | 15,228 | 1,243 | 158 | 7.17 | No | ? | Week 2 |
| 16 | [Mayonaka Heart Tune](https://myanimelist.net/anime/61211) (`61211`) | 38,656 | 28,734 | 2,439 | 372 | 7.28 | No | ? | Week 2 |
| 17 | [Uruwashi no Yoi no Tsuki](https://myanimelist.net/anime/61663) (`61663`) | 34,960 | 30,836 | 2,150 | 359 | 7.52 | No | ? | Week 2 |
| 18 | [Isekai no Sata wa Shachiku Shidai](https://myanimelist.net/anime/60226) (`60226`) | 26,097 | 13,238 | 3,938 | 388 | 7.20 | No | ? | Week 2 |
| 19 | ["Omae Gotoki ga Maou ni Kateru to Omouna" to Yuusha Party wo Tsuihou sareta node, Outo de Kimama ni Kurashitai](https://myanimelist.net/anime/61587) (`61587`) | 25,138 | 13,390 | 2,751 | 79 | 6.21 | No | ? | Week 2 |
| 20 | [Eris no Seihai](https://myanimelist.net/anime/60151) (`60151`) | 24,460 | 17,978 | 2,470 | 86 | 7.09 | No | ? | Week 2 |
| 21 | [Tensei shitara Dragon no Tamago datta](https://myanimelist.net/anime/61207) (`61207`) | 23,615 | 8,845 | 1,288 | 63 | 6.42 | No | ? | Week 2 |
| 22 | [Trigun Stargaze](https://myanimelist.net/anime/54863) (`54863`) | 23,209 | 43,862 | 1,210 | 199 | 6.88 | No | ? | Week 2 |
| 23 | [Maou no Musume wa Yasashisugiru!!](https://myanimelist.net/anime/61884) (`61884`) | 22,423 | 13,233 | 2,499 | 106 | 7.38 | No | ? | Week 2 |
| 24 | [Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari](https://myanimelist.net/anime/60395) (`60395`) | 21,785 | 20,291 | 1,683 | 134 | 7.63 | No | ? | Week 2 |
| 25 | [29-sai Dokushin Chuuken Boukensha no Nichijou](https://myanimelist.net/anime/61637) (`61637`) | 21,756 | 9,863 | 2,845 | 51 | 6.58 | No | ? | Week 2 |
| 26 | [Osananajimi to wa Love Comedy ni Naranai](https://myanimelist.net/anime/61359) (`61359`) | 21,444 | 12,789 | 2,294 | 85 | 6.44 | No | ? | Week 2 |
| 27 | [Kaya-chan wa Kowakunai](https://myanimelist.net/anime/60223) (`60223`) | 20,999 | 17,558 | 1,652 | 146 | 7.42 | No | ? | Week 2 |
| 28 | [Medalist 2nd Season](https://myanimelist.net/anime/61335) (`61335`) | 20,213 | 15,529 | 176 | 135 | 8.47 | Yes | ? | Week 3+ |
| 29 | [Akuyaku Reijou wa Ringoku no Outaishi ni Dekiai sareru](https://myanimelist.net/anime/62000) (`62000`) | 19,691 | 15,340 | 3,457 | 130 | 6.09 | No | ? | Week 2 |
| 30 | [Golden Kamuy: Saishuushou](https://myanimelist.net/anime/55772) (`55772`) | 19,639 | 32,531 | 214 | 143 | 8.44 | No | ? | Week 2 |
| 31 | [Kirei ni Shitemoraemasu ka.](https://myanimelist.net/anime/61782) (`61782`) | 19,065 | 15,835 | 2,239 | 112 | 6.93 | No | ? | Week 2 |
| 32 | [Darwin Jihen](https://myanimelist.net/anime/58886) (`58886`) | 18,313 | 17,206 | 2,785 | 75 | 6.60 | No | ? | Week 2 |
| 33 | [Hanazakari no Kimitachi e](https://myanimelist.net/anime/58861) (`58861`) | 18,302 | 11,537 | 1,615 | 123 | 6.97 | No | ? | Week 1 |
| 34 | [Dead Account](https://myanimelist.net/anime/61196) (`61196`) | 18,182 | 15,151 | 2,767 | 97 | 6.62 | No | ? | Week 2 |
| 35 | [MF Ghost 3rd Season](https://myanimelist.net/anime/60602) (`60602`) | 17,543 | 11,157 | 271 | 99 | 7.84 | Yes | ? | Week 1 |
| 36 | [Champignon no Majo](https://myanimelist.net/anime/60509) (`60509`) | 16,965 | 12,685 | 2,450 | 57 | 6.82 | No | ? | Week 2 |
| 37 | [Odayaka Kizoku no Kyuuka no Susume.](https://myanimelist.net/anime/60071) (`60071`) | 15,731 | 10,385 | 2,232 | 79 | 6.82 | No | ? | Week 2 |
| 38 | [Dark Moon: Tsuki no Saidan](https://myanimelist.net/anime/59853) (`59853`) | 13,574 | 12,689 | 2,063 | 147 | 6.44 | No | ? | Week 2 |
| 39 | [Yuusha no Kuzu](https://myanimelist.net/anime/61217) (`61217`) | 11,938 | 9,868 | 2,127 | 27 | 6.57 | No | ? | Week 2 |
| 40 | [Jingai Kyoushitsu no Ningengirai Kyoushi](https://myanimelist.net/anime/62432) (`62432`) | 11,095 | 8,498 | 2,001 | 27 | 6.22 | No | ? | Week 2 |
| 41 | [Himesama "Goumon" no Jikan desu 2nd Season](https://myanimelist.net/anime/58524) (`58524`) | 10,007 | 13,130 | 363 | 55 | 7.67 | Yes | ? | Week 3+ |
| 42 | [Android wa Keiken Ninzuu ni Hairimasu ka??](https://myanimelist.net/anime/61694) (`61694`) | 9,630 | 6,107 | 483 | 39 | 6.22 | No | ? | Week 2 |
| 43 | [Goumon Baito-kun no Nichijou](https://myanimelist.net/anime/61886) (`61886`) | 9,187 | 7,221 | 2,753 | 50 | 6.74 | No | ? | Week 1 |
| 44 | [Arne no Jikenbo](https://myanimelist.net/anime/60255) (`60255`) | 8,711 | 9,898 | 2,251 | 35 | 6.27 | No | ? | Week 2 |
| 45 | [Douse, Koishite Shimaunda. 2nd Season](https://myanimelist.net/anime/61325) (`61325`) | 5,367 | 6,678 | 437 | 29 | 6.26 | Yes | ? | Week 2 |
| 46 | [Ao no Miburo: Serizawa Ansatsu-hen](https://myanimelist.net/anime/61333) (`61333`) | 3,433 | 4,726 | 272 | 24 | 7.19 | No | ? | Week 1 |

### Explicitly Blacklisted Winter 2026 Shows (Ineligible per FAL Rules)
- **Jujutsu Kaisen: Shimetsu Kaiyuu - Zenpen** (`57658`) — Watching: `282,770`, Members: `419,701`, Favs: `2,952`, Aired: `TBA`
- **Sousou no Frieren 2nd Season** (`59978`) — Watching: `259,490`, Members: `461,578`, Favs: `6,374`, Aired: `TBA`
- **Jigokuraku 2nd Season** (`55825`) — Watching: `157,331`, Members: `326,642`, Favs: `2,722`, Aired: `TBA`
- **[Oshi no Ko] 3rd Season** (`60058`) — Watching: `123,254`, Members: `232,332`, Favs: `1,675`, Aired: `TBA`

## 2. Growth Velocity Tables (Eligible Shows)
_Legend: 🔥 = annualized weekly pace >= 5,000 PTW/wk (breakout trigger); ⭐ = >= 2,000 PTW/wk (watchlist trigger)._

### 24-Hour Growth
_Insufficient history for 24-hour growth (need snapshot >= 12h old; current span: 2184.0h across 14 snapshot(s))._

### 3-Day Growth
_Insufficient history for 3-day growth (need snapshot >= 48h old; current span: 2184.0h across 14 snapshot(s))._

### 7-Day Growth (vs. `2026-03-22T22:01:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ikoku Nikki | 40,581 | +1,749 | +4.50% | +1,749 | No | Week 1 |
| 2 | Seihantai na Kimi to Boku | 48,060 | +1,247 | +2.66% | +1,247 | No | Week 2 |
| 3 | Kaya-chan wa Kowakunai | 17,558 | +400 | +2.33% | +400 | No | Week 2 |
| 4 | Shibou Yuugi de Meshi wo Kuu. | 32,671 | +399 | +1.24% | +399 | No | Week 2 |
| 5 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 20,291 | +295 | +1.48% | +295 | No | Week 2 |
| 6 | Kirei ni Shitemoraemasu ka. | 15,835 | +263 | +1.69% | +263 | No | Week 2 |
| 7 | Yuusha no Kuzu | 9,868 | +242 | +2.51% | +242 | No | Week 2 |
| 8 | Maou no Musume wa Yasashisugiru!! | 13,233 | +214 | +1.64% | +214 | No | Week 2 |
| 9 | Jingai Kyoushitsu no Ningengirai Kyoushi | 8,498 | +176 | +2.11% | +176 | No | Week 2 |
| 10 | Darwin Jihen | 17,206 | +175 | +1.03% | +175 | No | Week 2 |
| 11 | Uruwashi no Yoi no Tsuki | 30,836 | +170 | +0.55% | +170 | No | Week 2 |
| 12 | Tamon-kun Ima Docchi!? | 26,682 | +153 | +0.58% | +153 | No | Week 1 |
| 13 | Osananajimi to wa Love Comedy ni Naranai | 12,789 | +150 | +1.19% | +150 | No | Week 2 |
| 14 | Dead Account | 15,151 | +145 | +0.97% | +145 | No | Week 2 |
| 15 | Yuusha Party ni Kawaii Ko ga Ita node, Kokuhaku shitemita. | 23,562 | +132 | +0.56% | +132 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ikoku Nikki | 38,832 | 40,581 | +1,749 | +4.50% | No | Week 1 |
| 2 | Seihantai na Kimi to Boku | 46,813 | 48,060 | +1,247 | +2.66% | No | Week 2 |
| 3 | Yuusha no Kuzu | 9,626 | 9,868 | +242 | +2.51% | No | Week 2 |
| 4 | Kaya-chan wa Kowakunai | 17,158 | 17,558 | +400 | +2.33% | No | Week 2 |
| 5 | Jingai Kyoushitsu no Ningengirai Kyoushi | 8,322 | 8,498 | +176 | +2.11% | No | Week 2 |
| 6 | Goumon Baito-kun no Nichijou | 7,095 | 7,221 | +126 | +1.78% | No | Week 1 |
| 7 | Kirei ni Shitemoraemasu ka. | 15,572 | 15,835 | +263 | +1.69% | No | Week 2 |
| 8 | Maou no Musume wa Yasashisugiru!! | 13,019 | 13,233 | +214 | +1.64% | No | Week 2 |
| 9 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 19,996 | 20,291 | +295 | +1.48% | No | Week 2 |
| 10 | Arne no Jikenbo | 9,771 | 9,898 | +127 | +1.30% | No | Week 2 |
| 11 | Shibou Yuugi de Meshi wo Kuu. | 32,272 | 32,671 | +399 | +1.24% | No | Week 2 |
| 12 | Osananajimi to wa Love Comedy ni Naranai | 12,639 | 12,789 | +150 | +1.19% | No | Week 2 |
| 13 | Darwin Jihen | 17,031 | 17,206 | +175 | +1.03% | No | Week 2 |
| 14 | Dead Account | 15,006 | 15,151 | +145 | +0.97% | No | Week 2 |
| 15 | Ao no Miburo: Serizawa Ansatsu-hen | 4,685 | 4,726 | +41 | +0.88% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 1,306 | +165 | +14.46% | 75,574 | No | Week 1 |
| 2 | Ikoku Nikki | 973 | +165 | +20.42% | 40,581 | No | Week 1 |
| 3 | Seihantai na Kimi to Boku | 869 | +134 | +18.23% | 48,060 | No | Week 2 |
| 4 | Tamon-kun Ima Docchi!? | 1,049 | +109 | +11.60% | 26,682 | No | Week 1 |
| 5 | Fate/strange Fake | 929 | +109 | +13.29% | 69,944 | No | Week 1 |
| 6 | Mato Seihei no Slave 2 | 641 | +32 | +5.25% | 45,358 | Yes | Week 2 |
| 7 | Mayonaka Heart Tune | 372 | +31 | +9.09% | 28,734 | No | Week 2 |
| 8 | Shibou Yuugi de Meshi wo Kuu. | 417 | +30 | +7.75% | 32,671 | No | Week 2 |
| 9 | Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | 158 | +28 | +21.54% | 15,228 | No | Week 2 |
| 10 | Uruwashi no Yoi no Tsuki | 359 | +25 | +7.49% | 30,836 | No | Week 2 |
| 11 | Isekai no Sata wa Shachiku Shidai | 388 | +23 | +6.30% | 13,238 | No | Week 2 |
| 12 | Enen no Shouboutai: San no Shou Part 2 | 453 | +19 | +4.38% | 82,674 | Yes | Week 2 |
| 13 | Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru | 149 | +17 | +12.88% | 14,528 | No | Week 2 |
| 14 | Yuusha Party wo Oidasareta Kiyoubinbou | 270 | +15 | +5.88% | 22,252 | No | Week 1 |
| 15 | Medalist 2nd Season | 135 | +15 | +12.50% | 15,529 | Yes | Week 3+ |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | 130 | 158 | +28 | +21.54% | No | Week 2 |
| 2 | 29-sai Dokushin Chuuken Boukensha no Nichijou | 42 | 51 | +9 | +21.43% | No | Week 2 |
| 3 | Ikoku Nikki | 808 | 973 | +165 | +20.42% | No | Week 1 |
| 4 | Goumon Baito-kun no Nichijou | 42 | 50 | +8 | +19.05% | No | Week 1 |
| 5 | Seihantai na Kimi to Boku | 735 | 869 | +134 | +18.23% | No | Week 2 |
| 6 | Osananajimi to wa Love Comedy ni Naranai | 73 | 85 | +12 | +16.44% | No | Week 2 |
| 7 | Odayaka Kizoku no Kyuuka no Susume. | 68 | 79 | +11 | +16.18% | No | Week 2 |
| 8 | Okiraku Ryoushu no Tanoshii Ryouchi Bouei: Seisankei Majutsu de Na mo Naki Mura wo Saikyou no Jousai Toshi ni | 103 | 118 | +15 | +14.56% | No | Week 2 |
| 9 | Tensei shitara Dragon no Tamago datta | 55 | 63 | +8 | +14.55% | No | Week 2 |
| 10 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 1,141 | 1,306 | +165 | +14.46% | No | Week 1 |
| 11 | Fate/strange Fake | 820 | 929 | +109 | +13.29% | No | Week 1 |
| 12 | Eris no Seihai | 76 | 86 | +10 | +13.16% | No | Week 2 |
| 13 | Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru | 132 | 149 | +17 | +12.88% | No | Week 2 |
| 14 | Medalist 2nd Season | 120 | 135 | +15 | +12.50% | Yes | Week 3+ |
| 15 | Tamon-kun Ima Docchi!? | 940 | 1,049 | +109 | +11.60% | No | Week 1 |

### 14-Day Growth (vs. `2026-03-15T22:01:00Z`, Δ `336.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ikoku Nikki | 40,581 | +3,421 | +9.21% | +1,710 | No | Week 1 |
| 2 | Seihantai na Kimi to Boku | 48,060 | +2,800 | +6.19% | +1,400 | No | Week 2 |
| 3 | Shibou Yuugi de Meshi wo Kuu. | 32,671 | +993 | +3.13% | +496 | No | Week 2 |
| 4 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 75,574 | +979 | +1.31% | +489 | No | Week 1 |
| 5 | Fate/strange Fake | 69,944 | +960 | +1.39% | +480 | No | Week 1 |
| 6 | Kaya-chan wa Kowakunai | 17,558 | +894 | +5.36% | +447 | No | Week 2 |
| 7 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 20,291 | +795 | +4.08% | +397 | No | Week 2 |
| 8 | Mayonaka Heart Tune | 28,734 | +789 | +2.82% | +394 | No | Week 2 |
| 9 | Kirei ni Shitemoraemasu ka. | 15,835 | +715 | +4.73% | +357 | No | Week 2 |
| 10 | Uruwashi no Yoi no Tsuki | 30,836 | +595 | +1.97% | +297 | No | Week 2 |
| 11 | Tamon-kun Ima Docchi!? | 26,682 | +579 | +2.22% | +289 | No | Week 1 |
| 12 | Yuusha Party ni Kawaii Ko ga Ita node, Kokuhaku shitemita. | 23,562 | +555 | +2.41% | +277 | No | Week 2 |
| 13 | Yuusha no Kuzu | 9,868 | +520 | +5.56% | +260 | No | Week 2 |
| 14 | Osananajimi to wa Love Comedy ni Naranai | 12,789 | +508 | +4.14% | +254 | No | Week 2 |
| 15 | Dead Account | 15,151 | +465 | +3.17% | +232 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ikoku Nikki | 37,160 | 40,581 | +3,421 | +9.21% | No | Week 1 |
| 2 | Seihantai na Kimi to Boku | 45,260 | 48,060 | +2,800 | +6.19% | No | Week 2 |
| 3 | Yuusha no Kuzu | 9,348 | 9,868 | +520 | +5.56% | No | Week 2 |
| 4 | Kaya-chan wa Kowakunai | 16,664 | 17,558 | +894 | +5.36% | No | Week 2 |
| 5 | Jingai Kyoushitsu no Ningengirai Kyoushi | 8,083 | 8,498 | +415 | +5.13% | No | Week 2 |
| 6 | Kirei ni Shitemoraemasu ka. | 15,120 | 15,835 | +715 | +4.73% | No | Week 2 |
| 7 | Goumon Baito-kun no Nichijou | 6,918 | 7,221 | +303 | +4.38% | No | Week 1 |
| 8 | Osananajimi to wa Love Comedy ni Naranai | 12,281 | 12,789 | +508 | +4.14% | No | Week 2 |
| 9 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 19,496 | 20,291 | +795 | +4.08% | No | Week 2 |
| 10 | Arne no Jikenbo | 9,559 | 9,898 | +339 | +3.55% | No | Week 2 |
| 11 | Maou no Musume wa Yasashisugiru!! | 12,804 | 13,233 | +429 | +3.35% | No | Week 2 |
| 12 | Dead Account | 14,686 | 15,151 | +465 | +3.17% | No | Week 2 |
| 13 | Shibou Yuugi de Meshi wo Kuu. | 31,678 | 32,671 | +993 | +3.13% | No | Week 2 |
| 14 | Mayonaka Heart Tune | 27,945 | 28,734 | +789 | +2.82% | No | Week 2 |
| 15 | Ao no Miburo: Serizawa Ansatsu-hen | 4,599 | 4,726 | +127 | +2.76% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ikoku Nikki | 973 | +249 | +34.39% | 40,581 | No | Week 1 |
| 2 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 1,306 | +210 | +19.16% | 75,574 | No | Week 1 |
| 3 | Seihantai na Kimi to Boku | 869 | +206 | +31.07% | 48,060 | No | Week 2 |
| 4 | Tamon-kun Ima Docchi!? | 1,049 | +156 | +17.47% | 26,682 | No | Week 1 |
| 5 | Fate/strange Fake | 929 | +142 | +18.04% | 69,944 | No | Week 1 |
| 6 | Shibou Yuugi de Meshi wo Kuu. | 417 | +75 | +21.93% | 32,671 | No | Week 2 |
| 7 | Mato Seihei no Slave 2 | 641 | +46 | +7.73% | 45,358 | Yes | Week 2 |
| 8 | Mayonaka Heart Tune | 372 | +38 | +11.38% | 28,734 | No | Week 2 |
| 9 | Yuusha Party wo Oidasareta Kiyoubinbou | 270 | +38 | +16.38% | 22,252 | No | Week 1 |
| 10 | Enen no Shouboutai: San no Shou Part 2 | 453 | +36 | +8.63% | 82,674 | Yes | Week 2 |
| 11 | Uruwashi no Yoi no Tsuki | 359 | +35 | +10.80% | 30,836 | No | Week 2 |
| 12 | Isekai no Sata wa Shachiku Shidai | 388 | +33 | +9.30% | 13,238 | No | Week 2 |
| 13 | Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | 158 | +33 | +26.40% | 15,228 | No | Week 2 |
| 14 | Medalist 2nd Season | 135 | +28 | +26.17% | 15,529 | Yes | Week 3+ |
| 15 | Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru | 149 | +25 | +20.16% | 14,528 | No | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Champignon no Majo | 41 | 57 | +16 | +39.02% | No | Week 2 |
| 2 | Goumon Baito-kun no Nichijou | 37 | 50 | +13 | +35.14% | No | Week 1 |
| 3 | Ikoku Nikki | 724 | 973 | +249 | +34.39% | No | Week 1 |
| 4 | Seihantai na Kimi to Boku | 663 | 869 | +206 | +31.07% | No | Week 2 |
| 5 | 29-sai Dokushin Chuuken Boukensha no Nichijou | 40 | 51 | +11 | +27.50% | No | Week 2 |
| 6 | Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | 125 | 158 | +33 | +26.40% | No | Week 2 |
| 7 | Medalist 2nd Season | 107 | 135 | +28 | +26.17% | Yes | Week 3+ |
| 8 | Maou no Musume wa Yasashisugiru!! | 85 | 106 | +21 | +24.71% | No | Week 2 |
| 9 | Tensei shitara Dragon no Tamago datta | 51 | 63 | +12 | +23.53% | No | Week 2 |
| 10 | Shibou Yuugi de Meshi wo Kuu. | 342 | 417 | +75 | +21.93% | No | Week 2 |
| 11 | Odayaka Kizoku no Kyuuka no Susume. | 65 | 79 | +14 | +21.54% | No | Week 2 |
| 12 | Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru | 124 | 149 | +25 | +20.16% | No | Week 2 |
| 13 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 1,096 | 1,306 | +210 | +19.16% | No | Week 1 |
| 14 | Osananajimi to wa Love Comedy ni Naranai | 72 | 85 | +13 | +18.06% | No | Week 2 |
| 15 | Fate/strange Fake | 787 | 929 | +142 | +18.04% | No | Week 1 |

### Cumulative Growth Since First Snapshot (91.0 days) (vs. `2025-12-28T22:01:00Z`, Δ `2184.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 75,574 | +23,994 | +46.52% | +1,846 | No | Week 1 |
| 2 | Ikoku Nikki | 40,581 | +22,595 | +125.63% | +1,738 | No | Week 1 |
| 3 | Seihantai na Kimi to Boku | 48,060 | +20,343 | +73.40% | +1,565 | No | Week 2 |
| 4 | Shibou Yuugi de Meshi wo Kuu. | 32,671 | +17,468 | +114.90% | +1,344 | No | Week 2 |
| 5 | Maou no Musume wa Yasashisugiru!! | 13,233 | +7,958 | +150.86% | +612 | No | Week 2 |
| 6 | Mayonaka Heart Tune | 28,734 | +7,910 | +37.99% | +608 | No | Week 2 |
| 7 | Tamon-kun Ima Docchi!? | 26,682 | +7,563 | +39.56% | +582 | No | Week 1 |
| 8 | Kaya-chan wa Kowakunai | 17,558 | +6,622 | +60.55% | +509 | No | Week 2 |
| 9 | Kirei ni Shitemoraemasu ka. | 15,835 | +6,390 | +67.65% | +492 | No | Week 2 |
| 10 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 20,291 | +6,324 | +45.28% | +486 | No | Week 2 |
| 11 | Yuusha Party ni Kawaii Ko ga Ita node, Kokuhaku shitemita. | 23,562 | +6,191 | +35.64% | +476 | No | Week 2 |
| 12 | Yuusha Party wo Oidasareta Kiyoubinbou | 22,252 | +5,571 | +33.40% | +429 | No | Week 1 |
| 13 | Uruwashi no Yoi no Tsuki | 30,836 | +5,450 | +21.47% | +419 | No | Week 2 |
| 14 | Osananajimi to wa Love Comedy ni Naranai | 12,789 | +4,352 | +51.58% | +335 | No | Week 2 |
| 15 | Dark Moon: Tsuki no Saidan | 12,689 | +3,435 | +37.12% | +264 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Maou no Musume wa Yasashisugiru!! | 5,275 | 13,233 | +7,958 | +150.86% | No | Week 2 |
| 2 | Ikoku Nikki | 17,986 | 40,581 | +22,595 | +125.63% | No | Week 1 |
| 3 | Shibou Yuugi de Meshi wo Kuu. | 15,203 | 32,671 | +17,468 | +114.90% | No | Week 2 |
| 4 | Seihantai na Kimi to Boku | 27,717 | 48,060 | +20,343 | +73.40% | No | Week 2 |
| 5 | Kirei ni Shitemoraemasu ka. | 9,445 | 15,835 | +6,390 | +67.65% | No | Week 2 |
| 6 | Kaya-chan wa Kowakunai | 10,936 | 17,558 | +6,622 | +60.55% | No | Week 2 |
| 7 | Osananajimi to wa Love Comedy ni Naranai | 8,437 | 12,789 | +4,352 | +51.58% | No | Week 2 |
| 8 | Yuusha no Kuzu | 6,534 | 9,868 | +3,334 | +51.03% | No | Week 2 |
| 9 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 51,580 | 75,574 | +23,994 | +46.52% | No | Week 1 |
| 10 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 13,967 | 20,291 | +6,324 | +45.28% | No | Week 2 |
| 11 | Arne no Jikenbo | 6,871 | 9,898 | +3,027 | +44.05% | No | Week 2 |
| 12 | Jingai Kyoushitsu no Ningengirai Kyoushi | 5,922 | 8,498 | +2,576 | +43.50% | No | Week 2 |
| 13 | Tensei shitara Dragon no Tamago datta | 6,209 | 8,845 | +2,636 | +42.45% | No | Week 2 |
| 14 | Tamon-kun Ima Docchi!? | 19,119 | 26,682 | +7,563 | +39.56% | No | Week 1 |
| 15 | 29-sai Dokushin Chuuken Boukensha no Nichijou | 7,141 | 9,863 | +2,722 | +38.12% | No | Week 2 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 1,306 | +1,130 | +642.05% | 75,574 | No | Week 1 |
| 2 | Tamon-kun Ima Docchi!? | 1,049 | +966 | +1163.86% | 26,682 | No | Week 1 |
| 3 | Ikoku Nikki | 973 | +933 | +2332.50% | 40,581 | No | Week 1 |
| 4 | Seihantai na Kimi to Boku | 869 | +805 | +1257.81% | 48,060 | No | Week 2 |
| 5 | Fate/strange Fake | 929 | +625 | +205.59% | 69,944 | No | Week 1 |
| 6 | Shibou Yuugi de Meshi wo Kuu. | 417 | +365 | +701.92% | 32,671 | No | Week 2 |
| 7 | Isekai no Sata wa Shachiku Shidai | 388 | +342 | +743.48% | 13,238 | No | Week 2 |
| 8 | Enen no Shouboutai: San no Shou Part 2 | 453 | +287 | +172.89% | 82,674 | Yes | Week 2 |
| 9 | Mato Seihei no Slave 2 | 641 | +259 | +67.80% | 45,358 | Yes | Week 2 |
| 10 | Uruwashi no Yoi no Tsuki | 359 | +246 | +217.70% | 30,836 | No | Week 2 |
| 11 | Mayonaka Heart Tune | 372 | +232 | +165.71% | 28,734 | No | Week 2 |
| 12 | Yuusha Party wo Oidasareta Kiyoubinbou | 270 | +217 | +409.43% | 22,252 | No | Week 1 |
| 13 | Yuusha Party ni Kawaii Ko ga Ita node, Kokuhaku shitemita. | 196 | +128 | +188.24% | 23,562 | No | Week 2 |
| 14 | Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | 158 | +125 | +378.79% | 15,228 | No | Week 2 |
| 15 | Kaya-chan wa Kowakunai | 146 | +118 | +421.43% | 17,558 | No | Week 2 |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ikoku Nikki | 40 | 973 | +933 | +2332.50% | No | Week 1 |
| 2 | Seihantai na Kimi to Boku | 64 | 869 | +805 | +1257.81% | No | Week 2 |
| 3 | Tamon-kun Ima Docchi!? | 83 | 1,049 | +966 | +1163.86% | No | Week 1 |
| 4 | Isekai no Sata wa Shachiku Shidai | 46 | 388 | +342 | +743.48% | No | Week 2 |
| 5 | Shibou Yuugi de Meshi wo Kuu. | 52 | 417 | +365 | +701.92% | No | Week 2 |
| 6 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 176 | 1,306 | +1,130 | +642.05% | No | Week 1 |
| 7 | Kaya-chan wa Kowakunai | 28 | 146 | +118 | +421.43% | No | Week 2 |
| 8 | Okiraku Ryoushu no Tanoshii Ryouchi Bouei: Seisankei Majutsu de Na mo Naki Mura wo Saikyou no Jousai Toshi ni | 23 | 118 | +95 | +413.04% | No | Week 2 |
| 9 | Yuusha Party wo Oidasareta Kiyoubinbou | 53 | 270 | +217 | +409.43% | No | Week 1 |
| 10 | Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | 33 | 158 | +125 | +378.79% | No | Week 2 |
| 11 | Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru | 34 | 149 | +115 | +338.24% | No | Week 2 |
| 12 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 32 | 134 | +102 | +318.75% | No | Week 2 |
| 13 | Osananajimi to wa Love Comedy ni Naranai | 21 | 85 | +64 | +304.76% | No | Week 2 |
| 14 | Medalist 2nd Season | 40 | 135 | +95 | +237.50% | Yes | Week 3+ |
| 15 | Dead Account | 29 | 97 | +68 | +234.48% | No | Week 2 |

### Since Prior Snapshot (168.0h) (vs. `2026-03-22T22:01:00Z`, Δ `168.0h`)

#### Top PTW Risers — Absolute
| # | Title | PTW | Δ PTW | Δ % | Est/Wk | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ikoku Nikki | 40,581 | +1,749 | +4.50% | +1,749 | No | Week 1 |
| 2 | Seihantai na Kimi to Boku | 48,060 | +1,247 | +2.66% | +1,247 | No | Week 2 |
| 3 | Kaya-chan wa Kowakunai | 17,558 | +400 | +2.33% | +400 | No | Week 2 |
| 4 | Shibou Yuugi de Meshi wo Kuu. | 32,671 | +399 | +1.24% | +399 | No | Week 2 |
| 5 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 20,291 | +295 | +1.48% | +295 | No | Week 2 |
| 6 | Kirei ni Shitemoraemasu ka. | 15,835 | +263 | +1.69% | +263 | No | Week 2 |
| 7 | Yuusha no Kuzu | 9,868 | +242 | +2.51% | +242 | No | Week 2 |
| 8 | Maou no Musume wa Yasashisugiru!! | 13,233 | +214 | +1.64% | +214 | No | Week 2 |
| 9 | Jingai Kyoushitsu no Ningengirai Kyoushi | 8,498 | +176 | +2.11% | +176 | No | Week 2 |
| 10 | Darwin Jihen | 17,206 | +175 | +1.03% | +175 | No | Week 2 |
| 11 | Uruwashi no Yoi no Tsuki | 30,836 | +170 | +0.55% | +170 | No | Week 2 |
| 12 | Tamon-kun Ima Docchi!? | 26,682 | +153 | +0.58% | +153 | No | Week 1 |
| 13 | Osananajimi to wa Love Comedy ni Naranai | 12,789 | +150 | +1.19% | +150 | No | Week 2 |
| 14 | Dead Account | 15,151 | +145 | +0.97% | +145 | No | Week 2 |
| 15 | Yuusha Party ni Kawaii Ko ga Ita node, Kokuhaku shitemita. | 23,562 | +132 | +0.56% | +132 | No | Week 2 |

#### Top PTW Risers — Percentage (Baseline PTW >= 500)
| # | Title | Prev PTW | Curr PTW | Δ PTW | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Ikoku Nikki | 38,832 | 40,581 | +1,749 | +4.50% | No | Week 1 |
| 2 | Seihantai na Kimi to Boku | 46,813 | 48,060 | +1,247 | +2.66% | No | Week 2 |
| 3 | Yuusha no Kuzu | 9,626 | 9,868 | +242 | +2.51% | No | Week 2 |
| 4 | Kaya-chan wa Kowakunai | 17,158 | 17,558 | +400 | +2.33% | No | Week 2 |
| 5 | Jingai Kyoushitsu no Ningengirai Kyoushi | 8,322 | 8,498 | +176 | +2.11% | No | Week 2 |
| 6 | Goumon Baito-kun no Nichijou | 7,095 | 7,221 | +126 | +1.78% | No | Week 1 |
| 7 | Kirei ni Shitemoraemasu ka. | 15,572 | 15,835 | +263 | +1.69% | No | Week 2 |
| 8 | Maou no Musume wa Yasashisugiru!! | 13,019 | 13,233 | +214 | +1.64% | No | Week 2 |
| 9 | Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | 19,996 | 20,291 | +295 | +1.48% | No | Week 2 |
| 10 | Arne no Jikenbo | 9,771 | 9,898 | +127 | +1.30% | No | Week 2 |
| 11 | Shibou Yuugi de Meshi wo Kuu. | 32,272 | 32,671 | +399 | +1.24% | No | Week 2 |
| 12 | Osananajimi to wa Love Comedy ni Naranai | 12,639 | 12,789 | +150 | +1.19% | No | Week 2 |
| 13 | Darwin Jihen | 17,031 | 17,206 | +175 | +1.03% | No | Week 2 |
| 14 | Dead Account | 15,006 | 15,151 | +145 | +0.97% | No | Week 2 |
| 15 | Ao no Miburo: Serizawa Ansatsu-hen | 4,685 | 4,726 | +41 | +0.88% | No | Week 1 |

#### Top Favorites Risers — Absolute
| # | Title | Favs | Δ Favs | Δ % | PTW | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 1,306 | +165 | +14.46% | 75,574 | No | Week 1 |
| 2 | Ikoku Nikki | 973 | +165 | +20.42% | 40,581 | No | Week 1 |
| 3 | Seihantai na Kimi to Boku | 869 | +134 | +18.23% | 48,060 | No | Week 2 |
| 4 | Tamon-kun Ima Docchi!? | 1,049 | +109 | +11.60% | 26,682 | No | Week 1 |
| 5 | Fate/strange Fake | 929 | +109 | +13.29% | 69,944 | No | Week 1 |
| 6 | Mato Seihei no Slave 2 | 641 | +32 | +5.25% | 45,358 | Yes | Week 2 |
| 7 | Mayonaka Heart Tune | 372 | +31 | +9.09% | 28,734 | No | Week 2 |
| 8 | Shibou Yuugi de Meshi wo Kuu. | 417 | +30 | +7.75% | 32,671 | No | Week 2 |
| 9 | Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | 158 | +28 | +21.54% | 15,228 | No | Week 2 |
| 10 | Uruwashi no Yoi no Tsuki | 359 | +25 | +7.49% | 30,836 | No | Week 2 |
| 11 | Isekai no Sata wa Shachiku Shidai | 388 | +23 | +6.30% | 13,238 | No | Week 2 |
| 12 | Enen no Shouboutai: San no Shou Part 2 | 453 | +19 | +4.38% | 82,674 | Yes | Week 2 |
| 13 | Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru | 149 | +17 | +12.88% | 14,528 | No | Week 2 |
| 14 | Yuusha Party wo Oidasareta Kiyoubinbou | 270 | +15 | +5.88% | 22,252 | No | Week 1 |
| 15 | Medalist 2nd Season | 135 | +15 | +12.50% | 15,529 | Yes | Week 3+ |

#### Top Favorites Risers — Percentage (Baseline Favs >= 20)
| # | Title | Prev Favs | Curr Favs | Δ Favs | Δ % | Seq? | FAL Week |
| :---: | :--- | ---: | ---: | ---: | ---: | :---: | :---: |
| 1 | Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | 130 | 158 | +28 | +21.54% | No | Week 2 |
| 2 | 29-sai Dokushin Chuuken Boukensha no Nichijou | 42 | 51 | +9 | +21.43% | No | Week 2 |
| 3 | Ikoku Nikki | 808 | 973 | +165 | +20.42% | No | Week 1 |
| 4 | Goumon Baito-kun no Nichijou | 42 | 50 | +8 | +19.05% | No | Week 1 |
| 5 | Seihantai na Kimi to Boku | 735 | 869 | +134 | +18.23% | No | Week 2 |
| 6 | Osananajimi to wa Love Comedy ni Naranai | 73 | 85 | +12 | +16.44% | No | Week 2 |
| 7 | Odayaka Kizoku no Kyuuka no Susume. | 68 | 79 | +11 | +16.18% | No | Week 2 |
| 8 | Okiraku Ryoushu no Tanoshii Ryouchi Bouei: Seisankei Majutsu de Na mo Naki Mura wo Saikyou no Jousai Toshi ni | 103 | 118 | +15 | +14.56% | No | Week 2 |
| 9 | Tensei shitara Dragon no Tamago datta | 55 | 63 | +8 | +14.55% | No | Week 2 |
| 10 | Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | 1,141 | 1,306 | +165 | +14.46% | No | Week 1 |
| 11 | Fate/strange Fake | 820 | 929 | +109 | +13.29% | No | Week 1 |
| 12 | Eris no Seihai | 76 | 86 | +10 | +13.16% | No | Week 2 |
| 13 | Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru | 132 | 149 | +17 | +12.88% | No | Week 2 |
| 14 | Medalist 2nd Season | 120 | 135 | +15 | +12.50% | Yes | Week 3+ |
| 15 | Tamon-kun Ima Docchi!? | 940 | 1,049 | +109 | +11.60% | No | Week 1 |

## 3. Premiere Week Breakdown (Eligible Shows)
_Boundaries: **Week 1** `<= 2026-01-11`, **Week 2** `<= 2026-01-18`, **Week 3+** `> 2026-01-18` (after `2026-02-08` = Week 5 DQ risk), **TBA** = exact day unconfirmed._

### Week 1 (10 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Yuusha-kei ni Shosu: Choubatsu Yuusha 9004-tai Keimu Kiroku | TBA | 75,574 | 1,306 | ? | No | TBA |
| Yuusha Party wo Oidasareta Kiyoubinbou | TBA | 22,252 | 270 | ? | No | TBA |
| Fate/strange Fake | TBA | 69,944 | 929 | ? | No | TBA |
| Tamon-kun Ima Docchi!? | TBA | 26,682 | 1,049 | ? | No | TBA |
| Majutsushi Kunon wa Mieteiru | TBA | 13,811 | 103 | ? | No | TBA |
| Ikoku Nikki | TBA | 40,581 | 973 | ? | No | TBA |
| Hanazakari no Kimitachi e | TBA | 11,537 | 123 | ? | No | TBA |
| MF Ghost 3rd Season | TBA | 11,157 | 99 | ? | Yes | TBA |
| Goumon Baito-kun no Nichijou | TBA | 7,221 | 50 | ? | No | TBA |
| Ao no Miburo: Serizawa Ansatsu-hen | TBA | 4,726 | 24 | ? | No | TBA |

### Week 2 (34 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Seihantai na Kimi to Boku | TBA | 48,060 | 869 | ? | No | TBA |
| Enen no Shouboutai: San no Shou Part 2 | TBA | 82,674 | 453 | ? | Yes | TBA |
| Shibou Yuugi de Meshi wo Kuu. | TBA | 32,671 | 417 | ? | No | TBA |
| Kizoku Tensei: Megumareta Umare kara Saikyou no Chikara wo Eru | TBA | 14,528 | 149 | ? | No | TBA |
| Okiraku Ryoushu no Tanoshii Ryouchi Bouei: Seisankei Majutsu de Na mo Naki Mura wo Saikyou no Jousai Toshi ni | TBA | 12,653 | 118 | ? | No | TBA |
| Vigilante: Boku no Hero Academia Illegals 2nd Season | TBA | 33,698 | 104 | ? | Yes | TBA |
| Mato Seihei no Slave 2 | TBA | 45,358 | 641 | ? | Yes | TBA |
| Yuusha Party ni Kawaii Ko ga Ita node, Kokuhaku shitemita. | TBA | 23,562 | 196 | ? | No | TBA |
| Hell Mode: Yarikomizuki no Gamer wa Hai Settei no Isekai de Musou suru | TBA | 15,228 | 158 | ? | No | TBA |
| Mayonaka Heart Tune | TBA | 28,734 | 372 | ? | No | TBA |
| Uruwashi no Yoi no Tsuki | TBA | 30,836 | 359 | ? | No | TBA |
| Isekai no Sata wa Shachiku Shidai | TBA | 13,238 | 388 | ? | No | TBA |
| "Omae Gotoki ga Maou ni Kateru to Omouna" to Yuusha Party wo Tsuihou sareta node, Outo de Kimama ni Kurashitai | TBA | 13,390 | 79 | ? | No | TBA |
| Eris no Seihai | TBA | 17,978 | 86 | ? | No | TBA |
| Tensei shitara Dragon no Tamago datta | TBA | 8,845 | 63 | ? | No | TBA |
| Trigun Stargaze | TBA | 43,862 | 199 | ? | No | TBA |
| Maou no Musume wa Yasashisugiru!! | TBA | 13,233 | 106 | ? | No | TBA |
| Toumei Otoko to Ningen Onna: Sonouchi Fuufu ni Naru Futari | TBA | 20,291 | 134 | ? | No | TBA |
| 29-sai Dokushin Chuuken Boukensha no Nichijou | TBA | 9,863 | 51 | ? | No | TBA |
| Osananajimi to wa Love Comedy ni Naranai | TBA | 12,789 | 85 | ? | No | TBA |
| Kaya-chan wa Kowakunai | TBA | 17,558 | 146 | ? | No | TBA |
| Akuyaku Reijou wa Ringoku no Outaishi ni Dekiai sareru | TBA | 15,340 | 130 | ? | No | TBA |
| Golden Kamuy: Saishuushou | TBA | 32,531 | 143 | ? | No | TBA |
| Kirei ni Shitemoraemasu ka. | TBA | 15,835 | 112 | ? | No | TBA |
| Darwin Jihen | TBA | 17,206 | 75 | ? | No | TBA |
| Dead Account | TBA | 15,151 | 97 | ? | No | TBA |
| Champignon no Majo | TBA | 12,685 | 57 | ? | No | TBA |
| Odayaka Kizoku no Kyuuka no Susume. | TBA | 10,385 | 79 | ? | No | TBA |
| Dark Moon: Tsuki no Saidan | TBA | 12,689 | 147 | ? | No | TBA |
| Yuusha no Kuzu | TBA | 9,868 | 27 | ? | No | TBA |
| Jingai Kyoushitsu no Ningengirai Kyoushi | TBA | 8,498 | 27 | ? | No | TBA |
| Android wa Keiken Ninzuu ni Hairimasu ka?? | TBA | 6,107 | 39 | ? | No | TBA |
| Arne no Jikenbo | TBA | 9,898 | 35 | ? | No | TBA |
| Douse, Koishite Shimaunda. 2nd Season | TBA | 6,678 | 29 | ? | Yes | TBA |

### Week 3+ (2 eligible shows)
| Title | Aired From | PTW | Favs | Eps | Seq? | Studios |
| :--- | :---: | ---: | ---: | :---: | :---: | :--- |
| Medalist 2nd Season | TBA | 15,529 | 135 | ? | Yes | TBA |
| Himesama "Goumon" no Jikan desu 2nd Season | TBA | 13,130 | 55 | ? | Yes | TBA |

### TBA (0 eligible shows)
_None currently scheduled in this bucket._

## 5. New & Changed Entries Since Previous Snapshot
_No new shows, removed entries, episode updates, premiere date changes, or eligibility changes since the previous snapshot._

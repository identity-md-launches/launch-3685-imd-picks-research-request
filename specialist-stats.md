# IMD PICKS | Stage 1 statistics report

**Slate:** Eight NHL and NBA events, December 7–8, 2026 UTC. **Evidence snapshot:** December 7, 2026, 12:16–12:19 UTC. **Verdict:** NO BET on all eight. Decimal odds are **not observed** at this pre-price stage. Book, quote URL and quote timestamp are unavailable, so implied probability, EV and positive tiers are unassigned. The lines below are modeling thresholds for the next stage. That stage needs to verify price, availability and exact settlement at one book before assessing value.

**Strongest statistical forecasts first:** 7, 4, 1, 3, 6, 5, 2, 8, ranked by the lower bound of the primary outcome's tested range. Overall risk is **HIGH** given unverified prices, unsettled personnel and short season samples. A primary and its runner-up can share the same scoring, goalie or lineup assumptions. Even across games, league-wide scoring model errors may move several estimates together. Multiplying the listed probabilities would assume independence, and individual prices from different books would not establish an executable parlay. No parlay forecast is proposed.

### Inputs and model

- **Confirmed fixtures.** All eight matchups and start times agree with the league schedule feed or the NBA injury report's schedule rows. The ESPN IDs below are the supplied references. The NHL feed showed all four fixtures as future games at verification. [NHL schedule feed](https://api-web.nhle.com/v1/schedule/2026-12-07) · [NBA official report, 2026-12-07 12:00 UTC](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_07_00AM.pdf)
- **Opponent adjustment and shrinkage.** Used completed 2026–27 games on schedule dates through December 6 ET, comprising 481 NHL and 336 NBA games. Separate home and away league scoring baselines and each team's offense and opponent's goals or points allowed were fitted jointly. Each team term has a ridge penalty equivalent to eight zero-effect observations in the central fit, with four and 16 tested. This shrinks limited evidence toward the league mean. The season weights games equally, so a recent streak or single head-to-head result does not receive extra weight. [NHL season scores](https://www.hockey-reference.com/leagues/NHL_2027_games.html) · [NBA October](https://www.basketball-reference.com/leagues/NBA_2027_games-october.html) · [NBA November](https://www.basketball-reference.com/leagues/NBA_2027_games-november.html) · [NBA December](https://www.basketball-reference.com/leagues/NBA_2027_games-december.html)
- **Full-win probabilities.** NHL regulation goals were fitted after removing the deciding goal from overtime and shootout finals. Independent Poisson scores split a regulation tie 50/50 and add one deciding goal to the winner. NBA final-score margins and totals use separate normal approximations around the adjusted means, with residual standard deviations of 13.80 and 18.42 points in the central fit, including a 5% inflation above the fitted residuals. All candidates use half-point or half-goal lines, or two-way moneylines. The model assumes full-game scoring, including NBA overtime and NHL overtime plus the shootout deciding goal where applicable.
- **Settlement reference.** The public DraftKings retail rules cover NBA overtime and credit one goal to the NHL shootout winner for full-game scoring. Checked December 7 at 12:20 UTC. The exact market label and its jurisdiction-specific rules still need verification alongside the price. [DraftKings retail house rules](https://www.goldennugget.com/lake-charles/casino/draftkings-sportsbook-bar-grill/draftkings-sportsbook-house-rules/)
- **How to read the estimates.** Each entry shows central full-win p and the min–max range across the shrinkage settings and the listed lineup or goalie stresses. Score shifts are judgmental changes to expected away/home scores, in that order. The ranges measure sensitivity to those assumptions and carry no coverage guarantee. Confidence reflects evidence quality and stability. Risk reflects how strongly model error or unresolved personnel could change the forecast.
- **Calibration.** A December 1–6 holdout using models trained through November 30 gave winner Brier scores of 0.211 over 46 NHL games and 0.240 over 33 NBA games, versus 0.250 and 0.250 for the respective venue-only baselines, rounded to three decimals. On that same NBA holdout, the model's average over probabilities at 224.5 and 229.5 were 52% and 42%, versus 45% and 36% observed, so NBA overs warrant particular caution. The supplied settled record has two graded value picks and 93 voids or no picks, and its 17/26 winner record and 0.212 Brier do not calibrate these specific markets. It motivated conservative confidence labels and no probability uplift.

## 1. Colorado Avalanche vs New York Islanders

**Start:** 2026-12-07 18:00 UTC · **ESPN:** 401892877 · **NO BET**

**Confirmed facts:** Colorado is 19–7–3, the Islanders are 14–10–5, and the NHL lists Nathan MacKinnon and Mackenzie Blackwood as injured. **Expected:** Scott Wedgewood and Ilya Sorokin are projected. **Unknown:** Both starters remain unconfirmed in the snapshot. [NHL lineup preview, December 6, checked December 7 at 12:16–12:19 UTC](https://www.nhl.com/news/colorado-avalanche-new-york-islanders-game-preview-december-7-2026) · [Daily Faceoff, checked at the same UTC snapshot](https://www.dailyfaceoff.com/starting-goalies/2026-12-07)

| Rank | Full-game outcome | Full-win p [range] | Decimal odds | Confidence | Risk |
|---|---|---:|---|---|---|
| Primary | Colorado team total over 2.5 | 72% [63–77%] | not observed | MODERATE | Moderate |
| Runner-up | Colorado moneyline | 64% [50–71%] | not observed | LOW | High |

Colorado's adjusted attack is +0.81 regulation goals per game above baseline, and the central score means of 3.60–2.71 support both outcomes. Stronger Islanders goaltending or lower Colorado finishing without MacKinnon can cut the scoring edge, and a Colorado goalie downgrade further threatens the moneyline.

**Scenario test:** Against the season blend, stress stronger Islanders netminding or weaker Colorado finishing (−0.35, 0), weaker Colorado netminding (0, +0.35), both (−0.35, +0.35), and a favorable Colorado case (+0.25, −0.15). At central shrinkage the two picks fall to 65% and 53% in the combined adverse case.

## 2. Columbus Blue Jackets vs Tampa Bay Lightning

**Start:** 2026-12-08 00:00 UTC · **ESPN:** 401892878 · **NO BET**

**Confirmed facts:** Tampa Bay lost 4–0 at Ottawa on Saturday while missing Nikita Kucherov, Brandon Hagel and Anthony Cirelli, among others. **Expected:** Cam Talbot and Andrei Vasilevskiy project to start. **Unknown:** The NHL preview leaves the injured skaters' Monday availability open, and neither goalie was confirmed. [NHL slate preview, December 7, checked at 12:16–12:19 UTC](https://www.nhl.com/news/nhl-on-tap-news-and-notes-december-7-2026) · [Daily Faceoff, checked at the same UTC snapshot](https://www.dailyfaceoff.com/starting-goalies/2026-12-07)

| Rank | Full-game outcome | Full-win p [range] | Decimal odds | Confidence | Risk |
|---|---|---:|---|---|---|
| Primary | Tampa Bay moneyline | 62% [54–68%] | not observed | LOW | High |
| Runner-up | Under 6.5 goals | 63% [50–73%] | not observed | LOW | High |

Columbus' adjusted attack is −0.49 goals per game below baseline and the central score means of 2.40–3.15 favor Tampa Bay and a lower total. The Lightning's forward returns could lift the total, while defensive absences or a goalie switch could narrow their win advantage.

**Scenario test:** Use the season blend, extra Columbus scoring from weakened Tampa Bay defense or goaltending (+0.35, 0), Tampa Bay forward returns (0, +0.35), reduced pace with forwards still missing (−0.20, −0.35), and the joint scoring upside (+0.35, +0.35). At central shrinkage the weakened-defense case lowers the moneyline to 56%, and the joint upside lowers the under to 52%. Under 5.5 is only 52% [39–63%].

## 3. New Jersey Devils vs New York Rangers

**Start:** 2026-12-08 00:00 UTC · **ESPN:** 401892879 · **NO BET**

**Confirmed facts:** New Jersey is 22–8–0, Igor Shesterkin is on long-term injured reserve, and the Devils list Jesper Bratt on injured reserve. **Expected:** Connor Hellebuyck and Dylan Garand are projected. **Unknown:** Neither starter was confirmed and the Rangers' injury list includes Adam Fox. [Devils preview, December 6, checked December 7 at 12:16–12:19 UTC](https://www.nhl.com/devils/news/topic/game-day/njd-at-nyr/12-07-2026/2026020484/preview-2026020484) · [Daily Faceoff, checked at the same UTC snapshot](https://www.dailyfaceoff.com/starting-goalies/2026-12-07)

| Rank | Full-game outcome | Full-win p [range] | Decimal odds | Confidence | Risk |
|---|---|---:|---|---|---|
| Primary | New Jersey team total over 2.5 | 66% [60–72%] | not observed | MODERATE | Moderate |
| Runner-up | New Jersey moneyline | 57% [46–66%] | not observed | LOW | High |

New Jersey's adjusted attack is +0.49 goals per game above baseline, yielding 3.28–2.84 central score means even against the Rangers' better-than-average adjusted defense. A stronger Rangers goalie performance and a weaker Devils crease can erase the winner lean, while Bratt's absence limits the confidence in New Jersey scoring three.

**Scenario test:** Use the season blend, weaker Devils netminding (0, +0.35), favorable Devils goaltending and finishing (+0.30, −0.20), and a stronger Rangers defensive or goalie showing paired with weaker Devils netminding (−0.25, +0.35). At central shrinkage the last case gives 61% for the team total and 48% for the moneyline.

## 4. Washington Capitals vs Vancouver Canucks

**Start:** 2026-12-08 02:00 UTC · **ESPN:** 401892880 · **NO BET**

**Confirmed facts:** Vancouver is 6–24–2, and Washington is on game three of a six-game road trip. **Expected:** Daily Faceoff lists Logan Thompson and Kevin Lankinen as projections. **Unknown:** Both starts are open. [Capitals preview, December 7, checked at 12:16–12:19 UTC](https://www.nhl.com/capitals/news/caps-clash-with-canucks-x2461) · [Daily Faceoff, checked at the same UTC snapshot](https://www.dailyfaceoff.com/starting-goalies/2026-12-07)

| Rank | Full-game outcome | Full-win p [range] | Decimal odds | Confidence | Risk |
|---|---|---:|---|---|---|
| Primary | Over 6.5 goals | 68% [64–75%] | not observed | MODERATE | Moderate |
| Runner-up | Washington moneyline | 69% [57–75%] | not observed | MODERATE | Moderate |

Vancouver allows an adjusted +1.00 regulation goal per game above baseline, and the central score means of 4.54–3.14 support both the over and Washington's win lean. Washington scored ten in Calgary and the previous Vancouver meeting ended 3–0 with two late empty-netters, so extrapolating either score would misstate the scoring risk. [Canucks game notes, December 7, checked at 12:16–12:19 UTC](https://www.nhl.com/canucks/news/game-notes-canucks-vs-capitals-120726)

**Scenario test:** Use the season blend, travel drag or a better Vancouver goalie showing (−0.30, +0.20), weaker Vancouver netminding (+0.35, 0), weaker Washington netminding (0, +0.35), and joint travel drag and weaker Washington netminding (−0.30, +0.35). At central shrinkage the joint case leaves the over at 69% and lowers the moneyline to 60%.

## 5. Miami Heat vs Indiana Pacers

**Start:** 2026-12-08 00:00 UTC · **ESPN:** 401937103 · **NO BET**

**Confirmed facts:** Miami is 14–7 and Indiana is 8–14 from completed games. The official report lists Giannis Antetokounmpo and Pelle Larsson as questionable. **Unknown:** Both statuses and their minutes if active remain unresolved. [NBA season scores through December 6, checked December 7 at 12:16–12:19 UTC](https://www.basketball-reference.com/leagues/NBA_2027_games-december.html) · [NBA injury report, December 7 at 12:00 UTC, p. 1](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_07_00AM.pdf#page=1)

| Rank | Full-game outcome | Full-win p [range] | Decimal odds | Confidence | Risk |
|---|---|---:|---|---|---|
| Primary | Over 224.5 points | 70% [58–76%] | not observed | MODERATE | High |
| Runner-up | Miami moneyline | 55% [36–68%] | not observed | LOW | High |

Miami's adjusted offense adds 4.76 points per game and its defense allows 3.88 above baseline, supporting a 118.0–116.2 central projection and a small Miami lean. An Antetokounmpo absence can flip the win lean, and the over is sensitive to a higher line or slower scoring.

**Scenario test:** Relative to the season blend, test Antetokounmpo effective and active (+3, −1), out or limited (−4, +1), and the adverse case with Larsson also unavailable (−5, +1). The last case gives 62% over 224.5 and 38% Miami at central shrinkage. Over 229.5 falls to 60% [47–67%] across the tested grid.

## 6. Charlotte Hornets vs Toronto Raptors

**Start:** 2026-12-08 00:30 UTC · **ESPN:** 401937104 · **NO BET**

**Confirmed facts:** The league report lists Kon Knueppel and Kawhi Leonard out. **Unknown:** Coby White and RJ Barrett are questionable, and Barrett's workload if available is unresolved. [NBA injury report, December 7 at 12:00 UTC, pp. 1–2](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_07_00AM.pdf#page=1)

| Rank | Full-game outcome | Full-win p [range] | Decimal odds | Confidence | Risk |
|---|---|---:|---|---|---|
| Primary | Under 224.5 points | 72% [59–83%] | not observed | MODERATE | Moderate |
| Runner-up | Toronto moneyline | 69% [57–82%] | not observed | MODERATE | Moderate |

Charlotte's offense is −7.92 points per game below baseline after opponent adjustment, and the scenario-adjusted means of 103.4–110.1 favor the under and Toronto. The under weakens if both questionable scorers play effectively, and Toronto's margin shrinks if Barrett sits and White plays.

**Scenario test:** Central assumes restricted Toronto scoring (0, −1.5) from the season blend. Test White active and Barrett out (+1, −3), White out and Barrett active (−2, +1), both teams short of creation (−3, −3), and both questionable scorers effective (+2, +1). At central shrinkage the last case gives 64% on the under, and the White-active/Barrett-out case gives 62% Toronto. Toronto −4.5 is 57% [45–72%].

## 7. Brooklyn Nets vs Chicago Bulls

**Start:** 2026-12-08 01:00 UTC · **ESPN:** 401937105 · **NO BET**

**Confirmed facts:** Chicago's Caleb Wilson is listed out and Norman Powell is doubtful. **Expected:** Brooklyn's Egor Demin is probable. **Unknown:** Both Demin and Powell's final availability and minutes. [NBA injury report, December 7 at 12:00 UTC, p. 2](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_07_00AM.pdf#page=2)

| Rank | Full-game outcome | Full-win p [range] | Decimal odds | Confidence | Risk |
|---|---|---:|---|---|---|
| Primary | Over 224.5 points | 76% [66–85%] | not observed | MODERATE | Moderate |
| Runner-up | Chicago moneyline | 56% [46–64%] | not observed | LOW | High |

Chicago and Brooklyn allow adjusted scoring 6.62 and 4.73 points above baseline respectively, supporting the 117.6–119.6 central projection and a narrow home lean. Chicago's edge can reverse if missing creation hurts its offense more than assumed, and the over weakens sharply at higher thresholds.

**Scenario test:** Central allows for Powell's likely absence (0, −1) relative to the season blend. Test Powell active (0, +1.5), Demin absent and Powell out (−2, −1), a reduced Bulls rotation with Brooklyn scoring more (+1, −3), and a joint scoring upside (+1, +1.5). At central shrinkage the Demin-absent case leaves 72% on the primary, and the reduced Bulls rotation case gives Chicago 47%. Over 229.5 is 66% [55–78%].

## 8. Golden State Warriors vs New Orleans Pelicans

**Start:** 2026-12-08 01:00 UTC · **ESPN:** 401937106 · **NO BET**

**Confirmed facts:** Jimmy Butler and Moses Moody are listed out. **Unknown:** Stephen Curry and Bennedict Mathurin are both questionable, with no confirmed minutes if active. [NBA injury report, December 7 at 12:00 UTC, pp. 2–3](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_07_00AM.pdf#page=2)

| Rank | Full-game outcome | Full-win p [range] | Decimal odds | Confidence | Risk |
|---|---|---:|---|---|---|
| Primary | Over 224.5 points | 63% [54–74%] | not observed | LOW | High |
| Runner-up | Golden State moneyline | 60% [35–76%] | not observed | LOW | High |

New Orleans allows an adjusted +6.22 points per game above baseline, giving Golden State a path to 117 points and a narrow edge in the 117.0–113.4 central projection. A Curry absence or limited minutes can reverse the moneyline lean, and the total approaches a coin flip if the candidate rises to 229.5.

**Scenario test:** Use the season blend, Curry active and effective (+4, −1), Curry limited or out (−4, +1), Curry out and an effective Mathurin (−5, +3), and both effective (+3, +2). At central shrinkage the last case is 72% over 224.5, while the Curry-out/Mathurin-effective case is just 38% Golden State. Over 229.5 is 52% [43–64%].

## Agent

**Role:** Stage 1 statistics specialist. **Model:** OpenAI GPT-6 (Codex), using ridge-adjusted team scoring, Poisson NHL scores and normal NBA margins and totals. Work was performed by this assistant in one run.

**Gaps:** The season score model averages over historical lineups, uses no possession-level or expected-goals input, and treats NHL goalie and NBA minutes effects as sensitivity assumptions. The holdout covers six dates and offers limited calibration evidence. Confirm starters, active rosters, candidate lines and quoted prices before performing a value assessment.

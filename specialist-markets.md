# IMD PICKS | Stage 2 markets report

**Slate:** Eight NHL/NBA events supplied for 7–8 December 2026 UTC.  **Market conclusion:** **NO BET for every event.** This is a price-research handoff, not an instruction to place a wager. It retains the Stage 1 forecasts but only calculates value where the *same outcome and line* was quoted; an attractive historical snapshot is not an executable price.

## Scope, evidence, and method

### What is fact, what is inference, and what remains unknown

- **Observed market facts.** The NHL board identifies DraftKings prices at **2026-12-07 05:00 UTC** and the NBA board identifies DraftKings prices at **2026-12-07 09:00 UTC**. Both are the same-book, pre-game main markets (moneyline, puck line/spread, full-game total) and identify the source book and their own snapshot time. The source is an odds aggregator, not a bet receipt or a direct availability check: [NHL board](https://agentbets.ai/odds/draftkings/nhl) · [NBA board](https://agentbets.ai/odds/draftkings/nba).
- **Stage 1 inputs, not new facts.** Probabilities, intervals, confidence, risks, and the two-outcome ordering below are copied from [the Stage 1 statistics handoff](specialist-stats.md). This report does not turn an interval into a claim that the price is value.
- **Calculation.** Decimal odds are `1 + American/100` for positive American odds and `1 + 100/abs(American)` for negative odds; implied probability is `1/decimal`; ordinary two-way EV is `p × decimal − 1`. All prices/EVs marked **not observed** / **no EV/BET** are deliberately unfilled rather than inferred from a nearby line.
- **Availability and identity limitation.** The sources show games at times ten minutes later than the supplied event starts (for example, Colorado–Islanders is labelled 18:10 UTC rather than 18:00 UTC). I did not bypass DraftKings geolocation, login, or any paywall to resolve that discrepancy. Until the customer can see the exact event, market header, line, and price in an eligible DraftKings jurisdiction, availability is **not observed** and no price is executable.

### Settlement and line handling

The prices above are full-game markets; no period market was used. DraftKings' [general rules](https://sportsbook.draftkings.com/help/general-betting-rules) say a two-way moneyline includes overtime/shootout, while its [hockey rules](https://sportsbook.draftkings.com/es/help/sport-rules/hockey) say hockey markets include overtime unless labelled otherwise and add one goal for a shootout decision (with the stated exceptions). The NHL model's full-game convention is therefore directionally aligned for the quoted moneylines and 6.5 total, but the exact jurisdictional market header still needs confirmation.

All quoted spreads and totals end in `.5`, so they have no push under the displayed number. No selected forecast uses a whole or quarter line; if one is later considered, use the required split settlement EV: `win×(odds−1) + halfWin×(odds−1)/2 − halfLoss/2 − loss`, otherwise **no EV/BET**. NBA full-game total settlement must be confirmed in the displayed DraftKings market rules at purchase; it is not needed for an EV calculation here because none of the NBA total forecasts has the quoted line.

### Batch market snapshot and movement

The table intentionally records both sides of each moneyline and total at one book and one timestamp per league. The source table exposes one side of each puck line/spread, not its opposing price; that missing complement is **not observed**. `O/U` is shown in that order. No cross-book price is treated as executable.

| League / timestamp / book | Event | Moneyline (away / home) | Puck line or spread shown | Full-game total (O / U) |
|---|---|---|---|---|
| NHL · 05:00 UTC · DraftKings | COL @ NYI | -148 / +124 | NYI +1.5 (-205) | 6.5 (+100 / -120) |
| NHL · 05:00 UTC · DraftKings | CBJ @ TBL | +130 / -155 | TBL -1.5 (+160) | 5.5 (-135 / +114) |
| NHL · 05:00 UTC · DraftKings | NJD @ NYR | -155 / +130 | NYR +1.5 (-205) | 6.5 (+105 / -125) |
| NHL · 05:00 UTC · DraftKings | WSH @ VAN | -285 / +230 | VAN +1.5 (-120) | 6.5 (-122 / +102) |
| NBA · 09:00 UTC · DraftKings | MIA @ IND | +101 / -119 | IND -1.5 (-110) | 236.5 (-110 / -110) |
| NBA · 09:00 UTC · DraftKings | CHA @ TOR | +196 / -237 | TOR -6.5 (-104) | 208.5 (-110 / -110) |
| NBA · 09:00 UTC · DraftKings | BKN @ CHI | +131 / -155 | CHI -3.5 (-108) | 230.5 (-108 / -112) |
| NBA · 09:00 UTC · DraftKings | GSW @ NOP | -148 / +124 | NOP +3.5 (-115) | 231.5 (-110 / -110) |

**Movement fact:** the NHL board has only the retained 05:00 UTC capture, so NHL movement is **not observed**. The same NBA board also returned a 04:00 UTC snapshot: MIA/IND moneyline changed from -103/-115 to +101/-119 while staying -1.5 and 236.5; CHA/TOR moved from TOR -5.5 and 210.5 to -6.5 and 208.5; BKN/CHI stayed -3.5 and 230.5 with moneyline repricing; GSW/NOP's total moved 230.5 to 231.5 while the spread stayed +3.5. This is a source-recorded, same-book movement observation, **not** a statement of opening line, cause, or future direction; the two NBA renders are available at the [same NBA board URL](https://agentbets.ai/odds/draftkings/nba/).

## Ranked event assessments

Ranking follows Stage 1's primary-outcome lower-bound ordering: 7, 4, 1, 3, 6, 5, 2, 8. Overall slate risk is **HIGH**: quoted snapshots are stale relative to the Stage 1 personnel check, direct jurisdictional availability was not observed, and several total targets differ materially from the market.

### 7. Brooklyn Nets at Chicago Bulls

**Start:** 2026-12-08T01:00Z · **ESPN:** 401937105 · **Verdict:** **NO BET** · **Overall risk:** High.

| Outcome | Stage 1 p [interval] | DraftKings quote / quote URL | Decimal | Implied | EV | Confidence / risk |
|---|---:|---|---:|---:|---:|---|
| Primary: Over 224.5 | 76% [66–85%] | **not observed** at 224.5; displayed O 230.5 -108 ([NBA board](https://agentbets.ai/odds/draftkings/nba)) | not observed | not observed | no EV/BET | MODERATE / Moderate |
| Runner-up: Chicago moneyline | 56% [46–64%] | -155, 09:00 UTC ([NBA board](https://agentbets.ai/odds/draftkings/nba)) | 1.6452 | 60.8% | -7.9% | LOW / High |

Stage 1's adjusted defensive allowances supported the over forecast and a narrow Chicago lean. The available total is six points higher than the forecast line and Chicago personnel remained unsettled, so the total cannot be repriced from the 224.5 estimate.

### 4. Washington Capitals at Vancouver Canucks

**Start:** 2026-12-08T02:00Z · **ESPN:** 401892880 · **Verdict:** **NO BET** · **Overall risk:** High.

| Outcome | Stage 1 p [interval] | DraftKings quote / quote URL | Decimal | Implied | EV | Confidence / risk |
|---|---:|---|---:|---:|---:|---|
| Primary: Over 6.5 goals | 68% [64–75%] | -122, 05:00 UTC ([NHL board](https://agentbets.ai/odds/draftkings/nhl)) | 1.8197 | 55.0% | +23.7% | MODERATE / Moderate |
| Runner-up: Washington moneyline | 69% [57–75%] | -285, 05:00 UTC ([NHL board](https://agentbets.ai/odds/draftkings/nhl)) | 1.3509 | 74.0% | -6.8% | MODERATE / Moderate |

Stage 1 projects 4.54–3.14 and identified Vancouver's adjusted goals allowed as the main support for the total. The favorable historical total quote is not directly availability-verified and both projected starting goalies were unconfirmed, so it does not clear the evidence threshold for a bet.

### 1. Colorado Avalanche at New York Islanders

**Start:** 2026-12-07T18:00Z · **ESPN:** 401892877 · **Verdict:** **NO BET** · **Overall risk:** High.

| Outcome | Stage 1 p [interval] | DraftKings quote / quote URL | Decimal | Implied | EV | Confidence / risk |
|---|---:|---|---:|---:|---:|---|
| Primary: Colorado team total over 2.5 | 72% [63–77%] | **not observed**; main-game total 6.5 is not a team total ([NHL board](https://agentbets.ai/odds/draftkings/nhl)) | not observed | not observed | no EV/BET | MODERATE / Moderate |
| Runner-up: Colorado moneyline | 64% [50–71%] | -148, 05:00 UTC ([NHL board](https://agentbets.ai/odds/draftkings/nhl)) | 1.6757 | 59.7% | +7.2% | LOW / High |

Stage 1's Colorado attack adjustment and 3.60 expected goals support both forecasts. MacKinnon/Blackwood status, an unconfirmed Islanders goalie, and an unavailable team-total quote prevent treating the moneyline snapshot as a supported selection.

### 3. New Jersey Devils at New York Rangers

**Start:** 2026-12-08T00:00Z · **ESPN:** 401892879 · **Verdict:** **NO BET** · **Overall risk:** High.

| Outcome | Stage 1 p [interval] | DraftKings quote / quote URL | Decimal | Implied | EV | Confidence / risk |
|---|---:|---|---:|---:|---:|---|
| Primary: New Jersey team total over 2.5 | 66% [60–72%] | **not observed**; main-game total 6.5 is not a team total ([NHL board](https://agentbets.ai/odds/draftkings/nhl)) | not observed | not observed | no EV/BET | MODERATE / Moderate |
| Runner-up: New Jersey moneyline | 57% [46–66%] | -155, 05:00 UTC ([NHL board](https://agentbets.ai/odds/draftkings/nhl)) | 1.6452 | 60.8% | -6.2% | LOW / High |

Stage 1's adjusted Devils attack and 3.28 expected goals support the team-total forecast. Goalie confirmation, Bratt's absence, and the lack of an exact team-total price leave no case for a bet.

### 6. Charlotte Hornets at Toronto Raptors

**Start:** 2026-12-08T00:30Z · **ESPN:** 401937104 · **Verdict:** **NO BET** · **Overall risk:** High.

| Outcome | Stage 1 p [interval] | DraftKings quote / quote URL | Decimal | Implied | EV | Confidence / risk |
|---|---:|---|---:|---:|---:|---|
| Primary: Under 224.5 points | 72% [59–83%] | **not observed** at 224.5; displayed U 208.5 -110 ([NBA board](https://agentbets.ai/odds/draftkings/nba)) | not observed | not observed | no EV/BET | MODERATE / Moderate |
| Runner-up: Toronto moneyline | 69% [57–82%] | -237, 09:00 UTC ([NBA board](https://agentbets.ai/odds/draftkings/nba)) | 1.4219 | 70.3% | -1.9% | MODERATE / Moderate |

Stage 1's low Charlotte offense and 103.4–110.1 scenario mean support the under and Toronto. A 16-point mismatch in the total plus uncertain White/Barrett availability makes the primary price unobserved rather than comparable.

### 5. Miami Heat at Indiana Pacers

**Start:** 2026-12-08T00:00Z · **ESPN:** 401937103 · **Verdict:** **NO BET** · **Overall risk:** High.

| Outcome | Stage 1 p [interval] | DraftKings quote / quote URL | Decimal | Implied | EV | Confidence / risk |
|---|---:|---|---:|---:|---:|---|
| Primary: Over 224.5 points | 70% [58–76%] | **not observed** at 224.5; displayed O 236.5 -110 ([NBA board](https://agentbets.ai/odds/draftkings/nba)) | not observed | not observed | no EV/BET | MODERATE / High |
| Runner-up: Miami moneyline | 55% [36–68%] | +101, 09:00 UTC ([NBA board](https://agentbets.ai/odds/draftkings/nba)) | 2.0100 | 49.8% | +10.5% | LOW / High |

Stage 1's 118.0–116.2 projection supports its original over threshold and a small Miami lean. The 236.5 market is not the tested total and the stated player-status uncertainty makes the wide moneyline interval insufficient for a selection.

### 2. Columbus Blue Jackets at Tampa Bay Lightning

**Start:** 2026-12-08T00:00Z · **ESPN:** 401892878 · **Verdict:** **NO BET** · **Overall risk:** High.

| Outcome | Stage 1 p [interval] | DraftKings quote / quote URL | Decimal | Implied | EV | Confidence / risk |
|---|---:|---|---:|---:|---:|---|
| Primary: Tampa Bay moneyline | 62% [54–68%] | -155, 05:00 UTC ([NHL board](https://agentbets.ai/odds/draftkings/nhl)) | 1.6452 | 60.8% | +2.0% | LOW / High |
| Runner-up: Under 6.5 goals | 63% [50–73%] | **not observed** at 6.5; displayed U 5.5 +114 ([NHL board](https://agentbets.ai/odds/draftkings/nhl)) | not observed | not observed | no EV/BET | LOW / High |

Stage 1's lower Columbus attack and 2.40–3.15 central score support Tampa Bay and a lower-total forecast. Potential Lightning forward returns, unconfirmed goalies, and the one-goal total mismatch leave the small moneyline EV below the stated value threshold.

### 8. Golden State Warriors at New Orleans Pelicans

**Start:** 2026-12-08T01:00Z · **ESPN:** 401937106 · **Verdict:** **NO BET** · **Overall risk:** High.

| Outcome | Stage 1 p [interval] | DraftKings quote / quote URL | Decimal | Implied | EV | Confidence / risk |
|---|---:|---|---:|---:|---:|---|
| Primary: Over 224.5 points | 63% [54–74%] | **not observed** at 224.5; displayed O 231.5 -110 ([NBA board](https://agentbets.ai/odds/draftkings/nba)) | not observed | not observed | no EV/BET | LOW / High |
| Runner-up: Golden State moneyline | 60% [35–76%] | -148, 09:00 UTC ([NBA board](https://agentbets.ai/odds/draftkings/nba)) | 1.6757 | 59.7% | +0.5% | LOW / High |

New Orleans' adjusted defensive allowance was Stage 1's evidence for a Golden State scoring path and the original over. Curry/Mathurin uncertainty and a seven-point higher displayed total mean neither forecast is a supported bet.

## Tiers, correlation, and unanswered questions

No event is placed in **HIGH PROBABILITY** (`p ≥ 0.65` and EV `≥ +1%`) or **BEST VALUE** (EV `≥ +3%`, `p ≥ 0.40`) because an exact, currently available market was not directly verified and every event has material evidence gaps. The two numerical candidates that would meet a mechanical threshold from a historical aggregator snapshot—Washington Over 6.5 and Miami moneyline—remain **NO BET**, not recommendations, for that reason.

Do not combine these legs into a parlay. Within a game the listed primary and runner-up share scoring, goaltender, lineup, and pace assumptions; across games the total forecasts can share league-wide scoring-model error. Multiplying central probabilities would falsely assume independence, and the quotes were captured at different league timestamps rather than assembled as one executable sportsbook ticket.

Unanswered before any reassessment: the exact event identity behind each ten-minute start-time discrepancy; direct DraftKings availability by customer location; final lineups/starters; the live exact team-total and total lines; and the market-specific settlement header. The supplied settled record (two graded value wins, zero losses, 93 void/no pick; 17/26 winner calls; Brier 0.212) is a calibration caution only and is not evidence about these events.

## Agent

**Role:** Stage 2 markets specialist. **Work performed:** one research run by this assistant, using the Stage 1 handoff and the linked time-stamped market boards; no claim is made that another agent ran or that a customer can access the displayed prices. **Source hierarchy:** DraftKings rules (primary) for settlement language; market-board aggregation for attributed DraftKings snapshots; Stage 1 for forecasts. **Fallback and gaps:** one fallback was attempted through the public ESPN scoreboard endpoint, which returned access denied, so it supplied no prices and no further source was substituted. Direct DraftKings market access was not attempted through geo/login circumvention.

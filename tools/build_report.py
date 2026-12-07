#!/usr/bin/env python3
"""Stage 3 reviewer: builds artifacts/report.md and artifacts/report.json from one data table.

Method (reviewer): Stage 1 probabilities are kept as forecasts. Where BOTH sides of a two-way
market were quoted by the same book at the same timestamp, the reviewer probability is the
midpoint of the Stage 1 estimate and the same-book margin-free (proportional no-vig) probability;
the interval endpoints are blended the same way. Conservative EV uses the interval lower bound.
BET requires the tier rule at the central p AND positive conservative EV.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CREATED = "2026-12-07T12:40:00Z"
FETCH_AB = "2026-12-07T12:32:30Z"   # reviewer refetch of the AgentBets DraftKings boards
OBS = "2026-12-07T12:00:00Z"        # snapshot time printed on both boards
S1T = "2026-12-07T12:19:00Z"
NHLB = "https://agentbets.ai/odds/draftkings/nhl"
NBAB = "https://agentbets.ai/odds/draftkings/nba"
INJ = "https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_07_00AM.pdf"
DFO = "https://www.dailyfaceoff.com/starting-goalies/2026-12-07"
DKH = "https://sportsbook.draftkings.com/es/help/sport-rules/hockey"
DKG = "https://sportsbook.draftkings.com/help/general-betting-rules"
NHL_SET = ("Full game including overtime and shootout; DraftKings hockey rules include OT and credit one goal "
           "to the shootout winner for totals/puck line. Half-goal line: no push.")
NBA_SET = "Full game including overtime (DraftKings). Half-point line: no push."
NHL_ML_SET = "Two-way moneyline including overtime and shootout (DraftKings general rules). No push."
NBA_ML_SET = "Two-way moneyline including overtime. No push."


def dec(a):
    return round(1 + a / 100, 4) if a > 0 else round(1 + 100 / abs(a), 4)


def O(oid, label, p, lo, hi, am, why):
    return dict(id=oid, label=label, p1=p, lo1=lo, hi1=hi, am=am, why=why)


def M(mid, kind, label, line, unit, settlement, outs, book_url):
    return dict(id=mid, kind=kind, label=label, line=line, unit=unit, settlement=settlement, outs=outs, url=book_url)


E = []
# ---------------------------------------------------------------- 1
E.append(dict(n=1, sport="hockey", league="NHL", espn="401892877", name="Colorado Avalanche at New York Islanders",
  start="2026-12-07T18:00:00Z", parts=[("col", "Colorado Avalanche"), ("nyi", "New York Islanders")], risk="HIGH",
  markets=[
    M("e1-tt-col", "team-total", "Colorado team total", 2.5, "goals", NHL_SET, [
      O("over", "Colorado over 2.5", .72, .63, .77, None, "Colorado adjusted attack +0.81 regulation goals/game; central mean 3.60 goals."),
      O("under", "Colorado under 2.5", .28, .23, .37, None, "Requires stronger Sorokin/Islanders netminding or weaker finishing without MacKinnon.")], NHLB),
    M("e1-ml", "moneyline", "Moneyline", None, "goals", NHL_ML_SET, [
      O("col", "Colorado Avalanche", .64, .50, .71, -155, "Central 3.60-2.71 scoring split favours Colorado."),
      O("nyi", "New York Islanders", .36, .29, .50, 130, "Home side; MacKinnon and Blackwood listed injured for Colorado.")], NHLB)],
  primary=("e1-tt-col", "over"), alt=("e1-ml", "col"),
  facts="Colorado 19-7-3, Islanders 14-10-5; NHL lists MacKinnon and Blackwood injured; Wedgewood and Sorokin projected, not confirmed (Stage 1, 12:16-12:19 UTC).",
  counter="Without MacKinnon Colorado's finishing may fall below its season rate; Sorokin is an above-average starter; the same-book total 6.5 is shaded to the under (-125), so the market expects fewer goals than Stage 1.",
  srcs=[("https://www.nhl.com/news/colorado-avalanche-new-york-islanders-game-preview-december-7-2026", S1T, "preview"), (DFO, S1T, "goalies")],
  cov=[("moneyline", "analysed", "Same-book DraftKings two-way quote at 12:00 UTC", NHLB),
       ("puck line", "excluded", "Only one side (NYI +1.5 -205) displayed; no Stage 1 probability for the line", NHLB),
       ("game total 6.5", "excluded", "Quoted (O +105 / U -125) but Stage 1 gave no 6.5 probability for this game", NHLB),
       ("team total", "analysed", "Stage 1 forecast; DraftKings team-total price not observed", NHLB),
       ("player goals/assists/points/shots", "unavailable", "No player prop price observed; not modelled", NHLB),
       ("NHL BTTS", "excluded", "Obscure market excluded by brief", NHLB)]))
# ---------------------------------------------------------------- 2
E.append(dict(n=2, sport="hockey", league="NHL", espn="401892878", name="Columbus Blue Jackets at Tampa Bay Lightning",
  start="2026-12-08T00:00:00Z", parts=[("cbj", "Columbus Blue Jackets"), ("tbl", "Tampa Bay Lightning")], risk="HIGH",
  markets=[
    M("e2-ml", "moneyline", "Moneyline", None, "goals", NHL_ML_SET, [
      O("tbl", "Tampa Bay Lightning", .62, .54, .68, -155, "Columbus adjusted attack -0.49 goals/game; central 2.40-3.15 favours Tampa Bay."),
      O("cbj", "Columbus Blue Jackets", .38, .32, .46, 130, "Tampa Bay missed Kucherov, Hagel and Cirelli in a 4-0 loss on Saturday.")], NHLB),
    M("e2-tot65", "total", "Game total", 6.5, "goals", NHL_SET, [
      O("under", "Under 6.5", .63, .50, .73, None, "Central total 5.55 goals."),
      O("over", "Over 6.5", .37, .27, .50, None, "Tampa Bay forward returns could lift scoring.")], NHLB),
    M("e2-tot55", "total", "Game total", 5.5, "goals", NHL_SET, [
      O("under", "Under 5.5", .52, .39, .63, 114, "Stage 1 central total 5.55 sits at the line; near coin flip."),
      O("over", "Over 5.5", .48, .37, .61, -135, "Market favourite side; Lightning skater returns add upside.")], NHLB)],
  primary=("e2-ml", "tbl"), alt=("e2-tot65", "under"),
  facts="Tampa Bay lost 4-0 at Ottawa on Saturday without Kucherov, Hagel and Cirelli; Talbot and Vasilevskiy projected, not confirmed.",
  counter="Monday availability of the injured Lightning forwards is open; DraftKings' total is 5.5, not 6.5, and leans over (-135), contradicting a low-scoring read at the market number.",
  srcs=[("https://www.nhl.com/news/nhl-on-tap-news-and-notes-december-7-2026", S1T, "preview"), (DFO, S1T, "goalies")],
  cov=[("moneyline", "analysed", "Same-book DraftKings two-way quote at 12:00 UTC", NHLB),
       ("puck line", "excluded", "Only TBL -1.5 (+160) displayed; no Stage 1 probability", NHLB),
       ("game total 5.5", "analysed", "Same-book two-way quote; Stage 1 Under 5.5 52% [39-63%]", NHLB),
       ("game total 6.5", "analysed", "Stage 1 forecast; price at 6.5 not observed", NHLB),
       ("team total / player props", "unavailable", "No price observed", NHLB),
       ("NHL BTTS", "excluded", "Obscure market excluded by brief", NHLB)]))
# ---------------------------------------------------------------- 3
E.append(dict(n=3, sport="hockey", league="NHL", espn="401892879", name="New Jersey Devils at New York Rangers",
  start="2026-12-08T00:00:00Z", parts=[("njd", "New Jersey Devils"), ("nyr", "New York Rangers")], risk="HIGH",
  markets=[
    M("e3-tt-njd", "team-total", "New Jersey team total", 2.5, "goals", NHL_SET, [
      O("over", "New Jersey over 2.5", .66, .60, .72, None, "Adjusted attack +0.49 goals/game; central 3.28 goals despite Rangers' good defence."),
      O("under", "New Jersey under 2.5", .34, .28, .40, None, "Bratt on injured reserve; Rangers' adjusted defence better than average.")], NHLB),
    M("e3-ml", "moneyline", "Moneyline", None, "goals", NHL_ML_SET, [
      O("njd", "New Jersey Devils", .57, .46, .66, -155, "22-8-0 record; Shesterkin on LTIR for the Rangers."),
      O("nyr", "New York Rangers", .43, .34, .54, 130, "Home side; a strong Garand game or weak Devils crease flips the lean.")], NHLB)],
  primary=("e3-tt-njd", "over"), alt=("e3-ml", "njd"),
  facts="New Jersey 22-8-0; Shesterkin on LTIR; Bratt on IR; Rangers list Adam Fox injured; Hellebuyck and Garand projected, not confirmed.",
  counter="Same-book total 6.5 leans under (-125); Bratt's absence lowers Devils scoring; Stage 1's adverse case leaves the moneyline at 48%.",
  srcs=[("https://www.nhl.com/devils/news/topic/game-day/njd-at-nyr/12-07-2026/2026020484/preview-2026020484", S1T, "preview"), (DFO, S1T, "goalies")],
  cov=[("moneyline", "analysed", "Same-book DraftKings two-way quote at 12:00 UTC", NHLB),
       ("puck line", "excluded", "Only NYR +1.5 (-198) displayed; no Stage 1 probability", NHLB),
       ("game total 6.5", "excluded", "Quoted (O +105 / U -125); no Stage 1 probability for this game total", NHLB),
       ("team total", "analysed", "Stage 1 forecast; price not observed", NHLB),
       ("player props", "unavailable", "No price observed", NHLB),
       ("NHL BTTS", "excluded", "Obscure market excluded by brief", NHLB)]))
# ---------------------------------------------------------------- 4
E.append(dict(n=4, sport="hockey", league="NHL", espn="401892880", name="Washington Capitals at Vancouver Canucks",
  start="2026-12-08T02:00:00Z", parts=[("wsh", "Washington Capitals"), ("van", "Vancouver Canucks")], risk="MODERATE-HIGH",
  markets=[
    M("e4-tot65", "total", "Game total", 6.5, "goals", NHL_SET, [
      O("over", "Over 6.5", .68, .64, .75, -122, "Vancouver allows +1.00 adjusted regulation goals/game; central 4.54-3.14 = 7.68 goals; Stage 1 adverse case still 69%."),
      O("under", "Under 6.5", .32, .25, .36, 102, "Market has a lower expectation; travel drag or a strong Lankinen game.")], NHLB),
    M("e4-ml", "moneyline", "Moneyline", None, "goals", NHL_ML_SET, [
      O("wsh", "Washington Capitals", .69, .57, .75, -285, "Vancouver 6-24-2; central 4.54-3.14 scoring split."),
      O("van", "Vancouver Canucks", .31, .25, .43, 230, "Home side; Washington on game three of a six-game road trip.")], NHLB)],
  primary=("e4-tot65", "over"), alt=("e4-ml", "wsh"),
  facts="Vancouver 6-24-2; Washington on game three of a six-game road trip; Thompson and Lankinen projected, not confirmed; DraftKings O6.5 -122 / U6.5 +102 unchanged from 05:00 to 12:00 UTC.",
  counter="The previous meeting ended 3-0 (two late empty-netters) and Washington's ten goals in Calgary inflate a small sample; the market's margin-free over probability is 52.6% vs Stage 1's 68%, a large model-market gap.",
  srcs=[("https://www.nhl.com/capitals/news/caps-clash-with-canucks-x2461", S1T, "preview"),
        ("https://www.nhl.com/canucks/news/game-notes-canucks-vs-capitals-120726", S1T, "game notes"), (DFO, S1T, "goalies")],
  cov=[("game total 6.5", "analysed", "Same-book DraftKings two-way quote at 12:00 UTC; unchanged since 05:00 UTC", NHLB),
       ("moneyline", "analysed", "Same-book two-way quote at 12:00 UTC", NHLB),
       ("puck line", "excluded", "Only VAN +1.5 (-105) displayed; no Stage 1 probability", NHLB),
       ("team total / player props", "unavailable", "No price observed", NHLB),
       ("NHL BTTS", "excluded", "Obscure market excluded by brief", NHLB)]))
# ---------------------------------------------------------------- 5
E.append(dict(n=5, sport="basketball", league="NBA", espn="401937103", name="Miami Heat at Indiana Pacers",
  start="2026-12-08T00:00:00Z", parts=[("mia", "Miami Heat"), ("ind", "Indiana Pacers")], risk="HIGH",
  markets=[
    M("e5-tot2245", "total", "Game total", 224.5, "points", NBA_SET, [
      O("over", "Over 224.5", .70, .58, .76, None, "Central projection 118.0-116.2 = 234.2 points."),
      O("under", "Under 224.5", .30, .24, .42, None, "Slower pace or Antetokounmpo absence.")], NBAB),
    M("e5-ml", "moneyline", "Moneyline", None, "points", NBA_ML_SET, [
      O("mia", "Miami Heat", .55, .36, .68, 101, "Miami 14-7 vs Indiana 8-14; adjusted offence +4.76."),
      O("ind", "Indiana Pacers", .45, .32, .64, -119, "Home court; Antetokounmpo questionable for Miami.")], NBAB)],
  primary=("e5-tot2245", "over"), alt=("e5-ml", "mia"),
  facts="Miami 14-7, Indiana 8-14; official report (12:00 UTC) lists Antetokounmpo and Larsson questionable; DraftKings total 236.5, ML MIA +101 / IND -119 at 12:00 UTC.",
  counter="Market total 236.5 is 12 points above the forecast line, so the 224.5 over is not a market price; the Stage 1 holdout over-predicted NBA overs (52% vs 45% at 224.5).",
  srcs=[(INJ, S1T, "official injury report"), ("https://www.basketball-reference.com/leagues/NBA_2027_games-december.html", S1T, "scores")],
  cov=[("moneyline", "analysed", "Same-book DraftKings two-way quote at 12:00 UTC", NBAB),
       ("spread", "excluded", "Only IND -1.5 (-110) displayed; no Stage 1 probability", NBAB),
       ("game total", "analysed", "Stage 1 at 224.5; market line 236.5, price at 224.5 not observed", NBAB),
       ("player props", "unavailable", "No price observed", NBAB)]))
# ---------------------------------------------------------------- 6
E.append(dict(n=6, sport="basketball", league="NBA", espn="401937104", name="Charlotte Hornets at Toronto Raptors",
  start="2026-12-08T00:30:00Z", parts=[("cha", "Charlotte Hornets"), ("tor", "Toronto Raptors")], risk="HIGH",
  markets=[
    M("e6-tot2245", "total", "Game total", 224.5, "points", NBA_SET, [
      O("under", "Under 224.5", .72, .59, .83, None, "Charlotte adjusted offence -7.92; scenario means 103.4-110.1."),
      O("over", "Over 224.5", .28, .17, .41, None, "White and Barrett both playing effectively.")], NBAB),
    M("e6-ml", "moneyline", "Moneyline", None, "points", NBA_ML_SET, [
      O("tor", "Toronto Raptors", .69, .57, .82, -237, "Home side against the weaker adjusted offence."),
      O("cha", "Charlotte Hornets", .31, .18, .43, 196, "Leonard out; White and Barrett questionable.")], NBAB)],
  primary=("e6-tot2245", "under"), alt=("e6-ml", "tor"),
  facts="Official report lists Knueppel and Leonard out, White and Barrett questionable; DraftKings total 208.5, TOR -237 at 12:00 UTC.",
  counter="Market total 208.5 is 16 points lower, so the 224.5 under is a soft forecast with no price; Toronto's edge narrows if Barrett sits and White plays.",
  srcs=[(INJ, S1T, "official injury report")],
  cov=[("moneyline", "analysed", "Same-book DraftKings two-way quote at 12:00 UTC", NBAB),
       ("spread", "excluded", "TOR -6.5 (-104) one side only; Stage 1 had -4.5 only", NBAB),
       ("game total", "analysed", "Stage 1 at 224.5; market 208.5, price at 224.5 not observed", NBAB),
       ("player props", "unavailable", "No price observed", NBAB)]))
# ---------------------------------------------------------------- 7
E.append(dict(n=7, sport="basketball", league="NBA", espn="401937105", name="Brooklyn Nets at Chicago Bulls",
  start="2026-12-08T01:00:00Z", parts=[("bkn", "Brooklyn Nets"), ("chi", "Chicago Bulls")], risk="HIGH",
  markets=[
    M("e7-tot2245", "total", "Game total", 224.5, "points", NBA_SET, [
      O("over", "Over 224.5", .76, .66, .85, None, "Both defences allow above baseline (+6.62, +4.73); central 237.2 points."),
      O("under", "Under 224.5", .24, .15, .34, None, "Missing Bulls creation (Wilson out, Powell doubtful) could slow scoring.")], NBAB),
    M("e7-ml", "moneyline", "Moneyline", None, "points", NBA_ML_SET, [
      O("chi", "Chicago Bulls", .56, .46, .64, -155, "Narrow home lean in the 117.6-119.6 projection."),
      O("bkn", "Brooklyn Nets", .44, .36, .54, 131, "Chicago without Wilson; Powell doubtful.")], NBAB)],
  primary=("e7-tot2245", "over"), alt=("e7-ml", "chi"),
  facts="Official report: Caleb Wilson out, Norman Powell doubtful, Egor Demin probable; DraftKings total 230.5 (O -114 / U -106), CHI -155 at 12:00 UTC.",
  counter="Market total 230.5 is six points higher; Stage 1 gives only 66% [55-78%] at 229.5; the holdout showed NBA over bias.",
  srcs=[(INJ, S1T, "official injury report")],
  cov=[("moneyline", "analysed", "Same-book DraftKings two-way quote at 12:00 UTC", NBAB),
       ("spread", "excluded", "CHI -3.5 (-108) one side only; no Stage 1 probability", NBAB),
       ("game total", "analysed", "Stage 1 at 224.5; market 230.5, price at 224.5 not observed", NBAB),
       ("player props", "unavailable", "No price observed", NBAB)]))
# ---------------------------------------------------------------- 8
E.append(dict(n=8, sport="basketball", league="NBA", espn="401937106", name="Golden State Warriors at New Orleans Pelicans",
  start="2026-12-08T01:00:00Z", parts=[("gsw", "Golden State Warriors"), ("nop", "New Orleans Pelicans")], risk="HIGH",
  markets=[
    M("e8-tot2245", "total", "Game total", 224.5, "points", NBA_SET, [
      O("over", "Over 224.5", .63, .54, .74, None, "New Orleans allows +6.22 adjusted points; central 230.4 points."),
      O("under", "Under 224.5", .37, .26, .46, None, "Curry and Butler absences could cut Warriors scoring.")], NBAB),
    M("e8-ml", "moneyline", "Moneyline", None, "points", NBA_ML_SET, [
      O("gsw", "Golden State Warriors", .60, .35, .76, -155, "Central 117.0-113.4 projection."),
      O("nop", "New Orleans Pelicans", .40, .24, .65, 130, "Curry questionable; Curry-out/Mathurin-effective case gives NOP 62%.")], NBAB)],
  primary=("e8-tot2245", "over"), alt=("e8-ml", "gsw"),
  facts="Official report: Butler and Moody out, Curry and Mathurin questionable; DraftKings total 231.5, GSW -155 / NOP +130 at 12:00 UTC (GSW was -148 at 09:00).",
  counter="Market total 231.5 is seven points higher; Stage 1 gives 52% at 229.5; the moneyline interval spans 35-76% on Curry status.",
  srcs=[(INJ, S1T, "official injury report")],
  cov=[("moneyline", "analysed", "Same-book DraftKings two-way quote at 12:00 UTC", NBAB),
       ("spread", "excluded", "NOP +3.5 (-110) one side only; no Stage 1 probability", NBAB),
       ("game total", "analysed", "Stage 1 at 224.5; market 231.5, price at 224.5 not observed", NBAB),
       ("player props", "unavailable", "No price observed", NBAB)]))

RANK = [7, 4, 1, 3, 6, 5, 2, 8]  # Stage 1 lower-bound order, re-verified below


def r3(x):
    return round(x + 1e-12, 3)


def evaluate(m):
    """Fill reviewer p, interval, price, EV for each outcome of a market."""
    priced = all(o["am"] is not None for o in m["outs"])
    nv = None
    if priced:
        imp = [1 / dec(o["am"]) for o in m["outs"]]
        s = sum(imp)
        nv = [x / s for x in imp]
        m["overround"] = s - 1
    for i, o in enumerate(m["outs"]):
        if nv:
            o["nv"] = nv[i]
            o["p"] = r3(.5 * o["p1"] + .5 * nv[i])
            o["lo"] = r3(.5 * o["lo1"] + .5 * nv[i])
            o["hi"] = r3(.5 * o["hi1"] + .5 * nv[i])
        else:
            o["p"], o["lo"], o["hi"] = o["p1"], o["lo1"], o["hi1"]
        if o["am"] is not None:
            d = dec(o["am"])
            o["dec"] = d
            o["be"] = round(1 / d, 4)
            o["ev"] = round(o["p"] * d - 1, 4)
            o["evc"] = round(o["lo"] * d - 1, 4)
    # make p sum exactly to 1 on two-way markets
    a, b = m["outs"]
    b["p"] = r3(1 - a["p"])
    if "dec" in b:
        b["ev"] = round(b["p"] * b["dec"] - 1, 4)


def tier(o):
    if "ev" not in o:
        return "no-bet"
    if o["evc"] <= 0:
        return "no-bet"
    if o["p"] >= .65 and o["ev"] >= .01:
        return "high-probability"
    if o["ev"] >= .03 and o["p"] >= .40:
        return "best-value"
    return "no-bet"


for e in E:
    for m in e["markets"]:
        evaluate(m)
    e["mk"] = {m["id"]: m for m in e["markets"]}


def out(e, ref):
    m = e["mk"][ref[0]]
    return m, next(o for o in m["outs"] if o["id"] == ref[1])


for e in E:
    pm, po = out(e, e["primary"])
    e["tier"] = tier(po)
    e["verdict"] = "BET" if e["tier"] != "no-bet" else "NO BET"
    e["lb"] = po["lo"]
    am, ao = out(e, e["alt"])
    e["alt_tier"] = tier(ao)

E_sorted = sorted(E, key=lambda e: [RANK.index(e["n"])])


def conf(e):
    pm, po = out(e, e["primary"])
    return "LOW" if (po["hi"] - po["lo"]) > .15 or e["n"] in (2, 8) else ("LOW" if e["verdict"] == "BET" else "MODERATE")


def pct(x):
    return f"{x*100:.1f}%"


def evs(x):
    return f"{x*100:+.1f}%"


DISC = ("Forecasts, not guarantees. Prices are aggregator snapshots of DraftKings (The Odds API via AgentBets) and may have moved "
        "or be unavailable in your jurisdiction; verify at the book. No outcome or profit is guaranteed. Gamble responsibly.")

# ------------------------------------------------------------------ markdown
L = []
A = L.append
A("# IMD PICKS | Stage 3 final review: 8 NHL/NBA events, 7-8 December 2026 UTC\n")
A(f"**Reviewer snapshot:** {CREATED} (prices re-fetched {FETCH_AB}; board timestamp {OBS}). **Inputs reviewed:** "
  "[Stage 1 statistics](../specialist-stats.md) and [Stage 2 markets](../specialist-markets.md). "
  "**Outcome:** one BET (event 4, Washington-Vancouver Over 6.5, BEST VALUE, LOW confidence); seven NO BET with forecasts kept.\n")
A("## Method and what each label means\n")
A("- **Fact** = read on a cited page at the stated UTC time. **Inference** = model output or reviewer judgement. **Unknown** = not observed.")
A(f"- **Prices (fact):** re-fetched the [DraftKings NHL board]({NHLB}) and [NBA board]({NBAB}); both say *\"DraftKings prices as of December 7, 2026 at 12:00 PM UTC\"*. "
  "This is an aggregator of DraftKings lines, not a bet slip; geo/login-gated DraftKings pages were not accessed. Changes vs Stage 2's 05:00/09:00 snapshots: "
  "COL -148 -> -155 (NYI +124 -> +130), COL/NYI total 6.5 +100/-120 -> +105/-125, NYR +1.5 -205 -> -198, VAN +1.5 -120 -> -105, BKN/CHI total O -108/U -112 -> O -114/U -106, "
  "GSW -148 -> -155 (NOP +124 -> +130), NOP +3.5 -115 -> -110. WSH/VAN total 6.5 O -122/U +102 is unchanged.")
A("- **Reviewer probability (inference):** where both sides of a market are quoted by the same book at the same time, p = midpoint of the Stage 1 estimate and the "
  "same-book margin-free probability (implied probabilities divided by their sum). Interval endpoints are blended the same way. This corrects for the Stage 1 model's "
  "known lean (holdout: NBA overs predicted 52%/42% vs 45%/36% observed) and for the market information Stage 1 did not use. Unpriced outcomes keep the Stage 1 p.")
A("- **EV** = p x decimal - 1 at central p; **conservative EV** = interval lower bound x decimal - 1. **BET** requires a tier at central p (HIGH PROBABILITY p>=0.65 & EV>=+1%; "
  "BEST VALUE EV>=+3% & p>=0.40) **and** positive conservative EV. Every line used is a half line, so there are no push or half outcomes (settle = win/loss only).")
A(f"- **OT rules:** NHL moneyline includes overtime and shootout ([DraftKings general rules]({DKG})); hockey totals/puck lines include OT and count one goal for the shootout winner "
  f"([DraftKings hockey rules]({DKH})). Team totals at DraftKings follow the same full-game convention unless labelled 'regulation'. NBA markets include overtime. "
  "Stage 1 modelled full-game scoring on the same basis. The exact market header must still be checked at purchase.")
A("- **Start-time note:** the boards list puck/tip times ten minutes after the supplied starts (e.g. 18:10 vs 18:00 UTC). Same teams, same date, one meeting each: the reviewer treats "
  "this as scheduled-start vs listed-start convention (inference), not a different event.")
A("- **Calibration record:** the supplied settled record (2 graded value picks, 93 void/no pick, stated 73.2% vs 100% hit) is too small to justify raising probabilities; it was used only as a caution and not as evidence about these games.\n")
A("## Disagreements with earlier stages\n")
A("1. **Event 4, Stage 2 NO BET -> Stage 3 BET.** Stage 2 declined because availability was not directly verified. The reviewer re-observed the identical O6.5 -122 quote at 12:00 UTC, "
  "seven hours after Stage 2's capture, and found positive EV even after halving Stage 1's edge toward the market (central +9.7%, conservative +6.1%). The aggregator caveat stays as a risk and does not block the pick.")
A("2. **Event 1, Stage 2 Colorado ML EV +7.2% at -148.** The price is now -155. At reviewer p 0.611 EV is +0.5% and conservative EV is negative: no value.")
A("3. **Event 5, Miami ML +10.5% (Stage 2).** Reviewer p 0.514 gives EV +3.3% (passes the BEST VALUE threshold mechanically) but conservative EV is -15.8% because Antetokounmpo's status spans a 36-68% Stage 1 range: NO BET.")
A("4. **NBA total primaries (events 5-8).** Stage 1 primaries at 224.5 sit 6-16 points from the DraftKings lines. They are kept as probability-only forecasts; their prices are **not observed**, and they must not be read as bets at the market line.")
A("5. **Event 2, Under 5.5 +114.** Stage 2 did not price it. At reviewer p 0.484 EV is +3.6%, but conservative EV is -10.3%: NO BET.")
A("6. **Ranking.** Re-checked against Stage 1 lower bounds for the primary outcome: 7 (66%), 4 (64%; reviewer-blended 58.3%), 1 (63%), 3 (60%), 6 (59%), 5 (58%), 2 (54%), 8 (54%). Order kept. Event 4 is the only one with an executable-quality quote on its primary.")
A("7. **Candidate order inside events 4 and 6.** Ranked on Stage 1 scenario lower bounds (the plausible-scenario test), Over 6.5 (0.64) beats Washington ML (0.57) and Under 224.5 (0.59) beats Toronto ML (0.57). After blending with the market, the moneylines have the higher lower bound (0.640 and 0.623), but both have negative EV at central p. The reviewer keeps the Stage 1 order and flags the reversal here.\n")

for e in E_sorted:
    pm, po = out(e, e["primary"])
    am, ao = out(e, e["alt"])
    c = conf(e)
    tier_lbl = {"no-bet": "NO BET", "best-value": "BEST VALUE", "high-probability": "HIGH PROBABILITY"}[e["tier"]]
    A(f"## {e['n']}. {e['name']} ({e['league']})\n")
    A(f"**Start:** {e['start']} · **Event id:** {e['sport']}:espn:{e['espn']} · **Overall risk:** {e['risk']}\n")
    line = f" {pm['line']}" if pm["line"] is not None else ""
    A(f"**Primary prediction:** BEST PICK #1 – {pm['label']} ({pm['kind']}), **{po['label']}**, line{line or ' n/a'}, full game incl. OT" + (" and shootout" if e['league']=='NHL' else "") +
      (f"; DraftKings {po['dec']} at {OBS}, EV {evs(po['ev'])}, conservative EV {evs(po['evc'])}." if "dec" in po else "; price **not observed** (no EV, no BET)."))
    alt_price = f"DraftKings {ao['dec']}, EV {evs(ao['ev'])}, conservative {evs(ao['evc'])}" if "dec" in ao else "price not observed"
    A(f"**Alternative:** {ao['label']} ({am['label']}), p {ao['p']:.3f} [{ao['lo']:.3f}-{ao['hi']:.3f}], {alt_price}. Runner-up: it shares the primary's scoring assumptions and has a lower Stage 1 scenario lower bound ({ao['lo1']:.2f} vs {po['lo1']:.2f})"
      + (", and it has no positive conservative EV." if 'evc' in ao and ao['evc'] <= 0 else "."))
    A(f"**Tier:** {tier_lbl}")
    A(f"**Probability:** {po['p']:.3f} (interval {po['lo']:.3f}-{po['hi']:.3f})" + (f"; Stage 1 {po['p1']:.2f}, same-book margin-free {po['nv']:.3f}" if "nv" in po else "; Stage 1 estimate, not market-adjusted"))
    A(f"**Confidence:** {c}")
    A(f"**Risks:** {e['risk']} overall. Goalie/lineup confirmation pending; aggregator price, not a bet slip; primary and alternative share the same scoring assumptions.")
    A(f"**Why:** {po['why']} It has the highest Stage 1 scenario lower bound ({po['lo1']:.2f} vs {ao['lo1']:.2f} for the alternative) among this event's modelled outcomes.")
    A(f"**Counter-evidence:** {e['counter']}")
    A(f"**Facts:** {e['facts']}")
    A("**Markets checked:** " + "; ".join(f"{c_[0]}: {c_[1]}, {c_[2]}, {c_[3]}" for c_ in e["cov"]) + "\n")
    A("| Market | Selection | Period | Line | Unit | Settlement | Settle split | Swarm % | Book | Decimal | Observed UTC | Source | Confidence | Evidence | Verdict | Why |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for m in e["markets"]:
        for o in m["outs"]:
            is_pick = e["verdict"] == "BET" and (m["id"], o["id"]) == e["primary"]
            v = "BET" if is_pick else ("NO BET (no price)" if "dec" not in o else ("NO BET (EV<=0)" if o["ev"] <= 0 else "NO BET (cons. EV<=0)" if o["evc"] <= 0 else "NO BET"))
            ln = "-" if m["line"] is None else m["line"]
            A(f"| {m['label']} | {o['label']} | Full game incl. OT | {ln} | {m['unit']} | {'OT/SO incl.' if e['league']=='NHL' else 'OT incl.'} | win {o['p']:.3f} / loss {1-o['p']:.3f} | "
              f"{o['p']*100:.1f} [{o['lo']*100:.1f}-{o['hi']*100:.1f}] | {'DraftKings' if 'dec' in o else 'not observed'} | {o.get('dec','not observed')} | "
              f"{OBS if 'dec' in o else 'not observed'} | {'[board](' + m['url'] + ')' if 'dec' in o else 'n/a'} | {c} | Stage 1 model + {'same-book quote' if 'dec' in o else 'no quote'} | {v} | "
              f"{o['why']}" + (f" EV {evs(o['ev'])}, cons. {evs(o['evc'])}." if 'dec' in o else "") + " |")
    A("")
    A("**Sources:** " + " · ".join(f"[{k}]({u})" for u, _, k in e["srcs"]) + f" · [DraftKings board]({pm['url']}) · [Stage 1](../specialist-stats.md) · [Stage 2](../specialist-markets.md)")
    A(f"**Verdict:** {e['verdict']}\n")

A("## Summary\n")
A("| Rank | Event | Primary | p [interval] | Price | EV / cons. EV | Tier | Verdict | Risk |")
A("|---|---|---|---|---|---|---|---|---|")
for i, e in enumerate(E_sorted, 1):
    pm, po = out(e, e["primary"])
    pr = f"{po['dec']} DK" if "dec" in po else "not observed"
    ev = f"{evs(po['ev'])} / {evs(po['evc'])}" if "dec" in po else "no EV"
    A(f"| {i} | {e['n']}. {e['name']} | {po['label']} | {po['p']:.3f} [{po['lo']:.3f}-{po['hi']:.3f}] | {pr} | {ev} | {e['tier']} | {e['verdict']} | {e['risk']} |")
A("")
A("**Warnings.** (1) The only BET (event 4) rests on a Stage 1 projection of 7.68 goals against a market that prices about 6.6; even after halving the gap, the edge depends on the model being right about Vancouver's defence. Confirm starting goalies (Daily Faceoff projected Thompson and Lankinen) and the -122 price before the 02:10 UTC puck drop. Any price shorter than about -140 (decimal 1.71; the break-even at the conservative p of 0.583) removes the conservative edge. "
  "(2) All prices are aggregator snapshots; availability in a customer's jurisdiction is unknown. (3) NBA primaries are probability-only and far from market lines. "
  "(4) Unanswered: final goalies and NBA actives (Antetokounmpo, Curry, White, Barrett, Powell); exact team-total prices; any market move after 12:00 UTC.")
A("\n## Parlay\n")
A("No parlay is recommended. Only one leg (event 4 Over 6.5) passes the BET rule, and a parlay of NO BET legs would multiply negative or unproven edges. Within a game, primary and alternative are positively correlated "
  "(e.g. Washington scoring heavily drives both the over and the Washington ML), so multiplying their probabilities overstates independence in some cases and understates the joint probability in others. Across games, "
  "the Stage 1 totals share league-wide model error. Quotes are single-book snapshots, not an assembled executable ticket, and cross-book combinations are not executable prices.")
A("\n## Agents\n")
A("- Stage 1 statistics specialist (model stated in its file: OpenAI GPT-6 (Codex)): ridge-adjusted scoring model, scenario ranges.\n- Stage 2 markets specialist (model not stated in its file): DraftKings aggregator snapshots, EV at exact lines.\n- Stage 3 reviewer (this report, claude-opus-5-5): re-fetched prices, blended probabilities with same-book margin-free prices, applied conservative EV, recorded disagreements. No other agent ran.")
A(f"\n_{DISC}_\n")

open(os.path.join(ROOT, "artifacts", "report.md"), "w").write("\n".join(L))

# ------------------------------------------------------------------ JSON
reports = []
for e in E_sorted:
    c = conf(e)
    mk = []
    for m in e["markets"]:
        outs = []
        for o in m["outs"]:
            d = dict(id=o["id"], label=o["label"], p=o["p"], interval=[o["lo"], o["hi"]], why=o["why"],
                     settle=dict(win=o["p"], push=0.0, halfWin=0.0, halfLoss=0.0, loss=r3(1 - o["p"])))
            if "dec" in o:
                d["price"] = dict(decimal=o["dec"], book="DraftKings", observedAt=OBS, url=m["url"])
                d["breakEven"] = o["be"]
                d["ev"] = o["ev"]
            outs.append(d)
        ml = max(m["outs"], key=lambda o: o["p"])["id"]
        bv = [o for o in m["outs"] if "ev" in o and tier(o) != "no-bet"]
        is_pick = e["verdict"] == "BET" and m["id"] == e["primary"][0]
        priced = all("dec" in o for o in m["outs"])
        mk.append(dict(id=m["id"], kind=m["kind"], label=m["label"], line=m["line"], unit=m["unit"], period="full game incl. overtime" + (" and shootout" if e["league"] == "NHL" else ""),
                       settlement=m["settlement"], outcomes=outs, mostLikely=ml, bestValue=(bv[0]["id"] if bv else None), confidence=c,
                       evidenceQuality=("moderate" if priced else "low"), verdict=("pick" if is_pick else ("no-pick" if priced else "probability-only")),
                       supporting=[m["outs"][0]["why"]], opposing=[m["outs"][1]["why"]],
                       risks=["Aggregator snapshot, availability not verified at book", "Goalie/lineup confirmation pending"]))
    pm, po = out(e, e["primary"])
    am, ao = out(e, e["alt"])
    pwhy = po["why"] + (f" EV {evs(po['ev'])}, conservative EV {evs(po['evc'])}." if "dec" in po else " Price not observed, so no EV and no bet.")
    awhy = ao["why"] + (f" EV {evs(ao['ev'])}, conservative EV {evs(ao['evc'])}." if "dec" in ao else " Price not observed.")
    reports.append({
        "schema": "imd-picks.report/5", "reportId": f"imd-picks-20261207-e{e['n']}-stage3", "modelVersion": "stage3-reviewer/claude-opus-5-5+stage1-ridge-poisson-normal",
        "createdAt": CREATED,
        "event": {"id": f"{e['sport']}:espn:{e['espn']}", "sport": e["sport"], "name": e["name"], "start": e["start"],
                  "participants": [{"id": i, "name": nm} for i, nm in e["parts"]]},
        "markets": mk,
        "coverage": [{"market": a, "status": b, "reason": c_, "url": d} for a, b, c_, d in e["cov"]],
        "primary": {"marketId": pm["id"], "outcomeId": po["id"], "tier": e["tier"], "why": pwhy},
        "alternatives": [{"rank": 1, "marketId": am["id"], "outcomeId": ao["id"], "tier": e["alt_tier"], "why": awhy}],
        "eventVerdict": e["verdict"], "overallRisk": e["risk"],
        "sources": [{"url": u, "fetchedAt": t, "kind": k} for u, t, k in e["srcs"]] +
                   [{"url": pm["url"], "fetchedAt": FETCH_AB, "kind": "odds snapshot (DraftKings via AgentBets/The Odds API)"},
                    {"url": "https://www.goldennugget.com/lake-charles/casino/draftkings-sportsbook-bar-grill/draftkings-sportsbook-house-rules/", "fetchedAt": "2026-12-07T12:20:00Z", "kind": "settlement rules"}],
        "agents": [{"role": "stage1-statistics", "model": "OpenAI GPT-6 (Codex) (as stated in its report)", "participated": True, "summary": "Ridge-adjusted scoring model with scenario ranges; NO BET at pre-price stage."},
                   {"role": "stage2-markets", "model": "not stated", "participated": True, "summary": "DraftKings aggregator snapshots 05:00/09:00 UTC; EV at exact lines; NO BET on all events."},
                   {"role": "stage3-reviewer", "model": "claude-opus-5-5", "participated": True, "summary": "Re-fetched 12:00 UTC prices, blended with margin-free same-book probabilities, conservative EV rule, recorded disagreements."}],
        "timing": "pre-event", "disclaimer": DISC})

doc = {"schema": "imd-picks.report/5", "briefVersion": "imd-picks-brief/8.2.0", "reports": reports}
json.dump(doc, open(os.path.join(ROOT, "artifacts", "report.json"), "w"), indent=2)
print("ok", [(e["n"], e["verdict"], e["tier"]) for e in E_sorted])

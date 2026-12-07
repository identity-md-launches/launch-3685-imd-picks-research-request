# Stage 3 final review (IMD PICKS, 8 NHL/NBA events, 7-8 Dec 2026 UTC)

`tools/build_report.py` generates `artifacts/report.md` and `artifacts/report.json` from one data table. The inputs are the Stage 1 forecasts (`specialist-stats.md`), the Stage 2 market notes (`specialist-markets.md`), and DraftKings prices re-fetched by the reviewer from the AgentBets aggregator (board timestamp 2026-12-07 12:00 UTC).

**The question:** for each event, give one primary forecast and one alternative, each with a tier, EV and verdict.
**The result:** one BET (event 4, Over 6.5, BEST VALUE, LOW confidence). The other seven events are NO BET, with their forecasts kept.

**Limits:**
- The prices come from an aggregator, not a bet slip, and availability by jurisdiction was not verified.
- Goalies and NBA actives were not confirmed.
- The NBA total forecasts at 224.5 have no observed price.
- The reviewer probability blends the Stage 1 model with same-book prices that have the margin removed. That is a judgement, not a validated model.

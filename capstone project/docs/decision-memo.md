# Meridian Foundation decision memo

I used OpenAI Codex to integrate the Crocs and Meridian models, test the application, and draft this memo. I used Purdue GenAI Studio to review Crocs operating evidence. The analysis and decision are mine.

This project is for education only and is not investment advice.

## Decision and committee ask

Continue the existing Meridian paper pilot, defer a Crocs position, and keep live deployment at 0%. Ask the committee to **revise the integrated system before decision use**. Use the current build to reproduce the historical screening result and identify which conditions would need to change.

## Evidence as of the historical decision

The October 5, 2026 Meridian replay uses the October 4 ALFRED vintage, which reports a 5.24% Treasury yield for October 1. That activates the 65% equity cap. The constrained candidate holds 65% global equity, 32% investment-grade bonds, and 3% Treasury bills. Its modeled five-year annualized net return is 6.90%, with 11.04% annual volatility. Those estimates apply to the original four-sleeve candidate.

Project 1's September 24, 2026 Crocs valuation gives a $148.89 base value and a $69.83 downside value per share. Its 20% discount rule sets a $119.11 entry ceiling. The frozen $123.44 reference price exceeds that ceiling. The downside valuation implies a 43.43% loss from the reference price if the stock reprices to the modeled downside value.

The capstone tests replacing 1% of the total reserve in global equities with Crocs. Total equity stays at 65% and modeled turnover from the benchmark stays at 8%. The test uses the more adverse of the global equity shock and the Crocs downside-implied shock.

| Stress | Meridian only | With proposed Crocs position |
| --- | ---: | ---: |
| Equity and credit selloff | −11.04% | −11.32% |
| Sticky inflation | −9.72% | −10.04% |

The original portfolio already breaches the selloff loss stop. The Crocs position deepens that loss and pushes sticky inflation beyond the 10% loss stop. Sticky inflation also breaches its baseline volatility and bills limits. The observed price and portfolio stress results each support deferral. [Executed baseline](../visible-output.md)

The 60% benchmark equity weight and 65% rate-conditioned ceiling serve as comparison endpoints for paper testing. The benchmark lost 10.60% in the common selloff. A 60% equity mix with 3% bills and 37% investment-grade bonds also breached the stop at −10.48%. A note-heavy alternative cleared that one scenario at −9.19%, but failed the sticky-inflation bills floor. The 12% volatility cap and 10% stress stop are provisional pilot limits that still need committee calibration. [Portfolio robustness checks](validation-and-ai-use.md#portfolio-robustness-checks)

## Conditions for reconsideration

Revisit a paper position if the price clears a refreshed valuation ceiling, the operating evidence supports the thesis, and the proposed portfolio clears the applicable stress and mandate checks. The Project 1 operating rule calls for two subsequent reported quarters with at least 2% Crocs Brand growth, a HEYDUDE revenue decline no worse than 5%, and gross margin of at least 57%. Review new filings against those thresholds before returning to committee.

Before requesting live use, verify the proposed position's own expected return, volatility, and liquidity, confirm aggregate issuer exposure, and obtain a committee definition of the calendar-year loss rule. The valuation shock is a hypothetical repricing, with no estimated probability or timing. The portfolio stress is conditional on the specified shocks and costs. The operating evidence review can prioritize a follow-up question, with the analyst responsible for validating its interpretation.

The synthetic contradiction test confirmed that a favorable valuation gate can coincide with a portfolio loss stop. I recorded my WACC prediction, and the observed run matched its direction and decision. The pre-run GitHub commit is verified. The live Purdue review cited the correct source. I left its one-quarter follow-up question unaccepted and documented a two-quarter revision. [Validation and AI use](validation-and-ai-use.md)

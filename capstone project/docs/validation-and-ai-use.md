# Validation and AI use

## Sources and reuse

| Material input | Source and as-of date | Transformation and limitations |
| --- | --- | --- |
| CROX share price, projected cash flows, discount rates, and equity bridge | Frozen September 24, 2026 [Project 1 inputs](../crocs/inputs.json) and [model](../crocs/model.py) | Values are USD per share and dollar amounts are in USD millions. A common WACC adjustment adds the same number of percentage points to both cases. The price field is a scenario input. |
| Meridian asset-class inputs | [Project 2 training inputs](../project2/inputs.json) and [portfolio model](../project2/portfolio.py) | I reused the inputs from my Project 2 training exercise. They were frozen for the October 5, 2026 replay. The original calibration date, sample, and estimation method are unavailable. I treat them as illustrative assumptions. The portfolio baseline does not estimate CROX-specific expected return or covariance. |
| DGS10 | [ALFRED October 4, 2026 vintage](https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DGS10&vintage_date=2026-10-04&cosd=2026-09-20&coed=2026-10-04), October 1 observation of 5.24% | The saved historical replay triggers the 65% equity cap. The live admission path validates the vintage and excludes stale or ineligible observations. |
| Issuer limit and operating constraints | [Lab 13 mandate](https://github.com/JackRyan2424/Lab-13/blob/main/mandate-classification.md) | The proposed direct CROX position is limited to 8% assuming no other direct exposure. The screen still needs verified aggregate issuer exposure for decision use. |
| Operating evidence | [Q2 2026 release](https://investors.crocs.com/news-and-events/press-releases/press-release-details/2026/Crocs-Inc--Reports-Record-Second-Quarter-2026-Results-Raises-Full-Year-2026-Outlook/default.aspx) and [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1334036/000133403626000006/crox-20251231.htm) | Project 1 analyst summaries were checked against the reported year-over-year revenue, wholesale and gross-margin figures. The review considers only the frozen snapshot. |

## Known answer and cross-component test

The historical overlay and the synthetic contradiction test below both reproduced their expected outcomes. The tests show how valuation can change the stress result and how a portfolio stop can block a valuation pass.

## Locked Changed-Input Record

**Changed input:** CROX WACC adjustment from 0.00 to +1.00 percentage point.

**Held fixed:** CROX reference price of $123.44, proposed weight of 1.00% of the reserve, and the remaining valuation, Meridian allocation, and stress assumptions.

### Before-run prediction

Entering 1.00 in the WACC adjustment field adds 1 percentage point to both discount rates. The base WACC rises from 9.10% to 10.10%, and the downside WACC rises from 10.60% to 11.60%.

A higher WACC discounts Crocs’ future cash flows more heavily, so both the base and downside values fall, and the entry ceiling drops below $119.11. At the $123.44 reference price shown, Crocs still fails the price gate. The lower downside value also makes the projected losses with Crocs larger in both stress scenarios, reinforcing the decision to defer Crocs and keep the paper position at 0%.

**Screenshots:** [CROX before](../evidence/wacc-before-crox.png), [CROX after](../evidence/wacc-after-crox.png), [portfolio before](../evidence/wacc-before-portfolio.png), and [portfolio after](../evidence/wacc-after-portfolio.png).

**Observed WACC sensitivity:** With the adjustment at +1.00 percentage point, base value fell from $148.89 to $125.39, downside value fell from $69.83 to $59.91, and the entry ceiling fell from $119.11 to $100.31. The selloff with CROX worsened from −11.32% to −11.40% and sticky inflation from −10.04% to −10.12%. Both moved in the predicted direction. Crocs still failed the price gate and the decision stayed defer at 0%. The [pre-run GitHub commit](https://github.com/JackRyan2424/Capstone-Final-Project/commit/07b3d64665fac6e5a5ecedb7f28edac8fa2cfff8) contains the prediction and both before screenshots. GitHub timestamps the commit at 22:06:04 UTC on December 8, 2026. The first verified +1.00 app run followed at approximately 22:08:58 UTC, and the after screenshots were saved at 22:09:48 and 22:10:14 UTC.

## Generative AI and output validation

`ai_review.py::request_review` sends the frozen Project 1 operating evidence and the proposed two-quarter entry conditions to Purdue GenAI Studio. The model prioritizes a material operating uncertainty and proposes the next analyst question. The source statements are Project 1 analyst summaries of the [Q2 2026 Crocs release](https://investors.crocs.com/news-and-events/press-releases/press-release-details/2026/Crocs-Inc--Reports-Record-Second-Quarter-2026-Results-Raises-Full-Year-2026-Outlook/default.aspx) and [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1334036/000133403626000006/crox-20251231.htm).

`validate_review` requires the expected JSON fields and a verbatim match between the evidence ID and the quoted source statement. The analyst must separately accept the interpretation. A favorable quantitative screen with an incomplete review holds the paper position at 0%. An accepted review leaves numerical stops in force.

Guard check: a synthetic reply changed the HEYDUDE wholesale decline from 17.2% to 7.2%. The guard rejected the altered quote and accepted the exact source statement after correction. This fixture checks the guard. The live source and interpretation checks are below.

### Purdue reply and review

Purdue GenAI Studio returned the following reply through its API using `gpt-oss:120b` on December 9, 2026 at 22:19:50 UTC. The export preserves the exact prompt, raw reply, and app validation status. [Downloaded review evidence](../evidence/crox-ai-review.json)

```json
{
  "evidence_id": "Q2_BRANDS",
  "quote": "In Q2 2026, Crocs Brand revenue grew 4.3% and HEYDUDE revenue fell 5.7%.",
  "uncertainty": "Will HEYDUDE revenue decline improve to ≤5% in the next quarter?",
  "question": "Will HEYDUDE revenue decline be 5% or less in the upcoming quarter?"
}
```

**Source check.** The quote matches the frozen Q2_BRANDS record. Crocs reported 4.3% Crocs Brand growth and a 5.7% HEYDUDE decline on a reported basis. [Q2 release](https://investors.crocs.com/news-and-events/press-releases/press-release-details/2026/Crocs-Inc--Reports-Record-Second-Quarter-2026-Results-Raises-Full-Year-2026-Outlook/default.aspx)

**Codex challenge and proposed correction.** Retain the source quote and revise the question. Purdue identified the relevant HEYDUDE threshold but repeated it as a yes-or-no question. It did not distinguish possible causes or address the two-quarter entry requirement. The Q2 release reports that HEYDUDE wholesale fell 17.2% while direct-to-consumer sales grew 7.2%. These figures justify examining the channels separately. They leave the cause of the wholesale decline open.

> Across the next two reported quarters, what do HEYDUDE wholesale orders, retailer inventory and direct-to-consumer sales show about whether the revenue decline is narrowing to 5% or less, and whether any improvement is driven by restocking or stronger consumer demand?

The corrected question keeps the threshold and adds evidence the analyst can use to distinguish explanations. The review leaves the portfolio stop and the 0% CROX paper position in force. I left the app acceptance box unchecked. The export records that the source quote passed and the interpretation was not accepted as submitted.

## AI-use record

| Date | Tool | Key prompt | Disposition and check |
| --- | --- | --- | --- |
| 2026-12-08 | OpenAI Codex | “ok do purdue review real model response and everything else” | The Purdue request path and manual fallback are in the app. I can inspect the exact operating-evidence prompt in [ai_review.py](../ai_review.py). Tests rejected an altered quote and confirmed that a quote match leaves numerical stops in force. The December 9 live review is recorded above and linked in the Purdue row. |
| 2026-12-09 | OpenAI Codex | “use it to tweak tis project if applicable” | The capstone now includes benchmark and alternative-mix stresses and separate estimate, cost, window, and rate-trigger checks. The historical scenarios and the CROX action stay in place. |
| 2026-12-09 | Purdue GenAI Studio, `gpt-oss:120b` | [Exact operating-evidence prompt and raw reply](../evidence/crox-ai-review.json) | Source quote passed. I left the original question unaccepted. Codex proposed the two-quarter, channel-specific revision described above. |

Purdue and Codex both identified HEYDUDE as worth investigating. Purdue focused on the next headline revenue result. Codex compared the wholesale and direct-to-consumer figures and proposed a question that distinguishes possible drivers over the two-quarter window.


## Cold run

Local replay verified December 8, 2026, on Windows with Python 3.12 and Streamlit 1.66.0 using dependencies installed from `project2/requirements.txt` into a temporary directory. The unrestricted dependency install resolved a network restriction on the first attempt. The integrated app reproduced the $119.11 price ceiling, −11.32% combined selloff and −10.04% sticky-inflation result at the default 1% position and zero WACC adjustment.

The four capstone tests, 17 reused Crocs tests, and five reused Meridian tests passed. Streamlit AppTest verified that the historical baseline renders, the Purdue credential form is available, and the baseline paper position is 0%. A local HTTP health check also passed. On December 9, 2026, I verified reviewer access by downloading a fresh public GitHub archive of [commit 1a51a02](https://github.com/JackRyan2424/Capstone-Final-Project/commit/1a51a02310d11d0f86561f6e4b5c9928189c4833).

From the extracted archive, all four capstone tests passed and Streamlit AppTest reproduced both WACC cases: −11.32% and −10.04% at 0.00, then −11.40% and −10.12% at +1.00. The test used the existing isolated dependency installation and required no Purdue credentials.

### Integrated screening evidence

- Historical baseline: the $123.44 CROX price exceeds the $119.11 ceiling. Replacing 1% of the equity fund with CROX takes the combined selloff from -11.04% to -11.32% and sticky inflation from -9.72% to -10.04%. See [executed output](../visible-output.md).
- Independent synthetic contradiction: a $70 price clears the $80 ceiling, but the proposed 4% stock weight moves the portfolio from a 9.143% stress loss to an 11.444% stress loss. The allocation remains 0%. A separate test rejects a nonpositive shared price. These are automated checks rather than the student’s Locked Changed-Input Record.
- The screen applies the more adverse of the CROX downside-implied shock and the equity shock, with a stock-price floor of zero. It assumes no other direct CROX exposure and uses the original Meridian volatility as a minimum screening check. CROX-specific covariance, liquidity, return assumptions and the operating evidence required for entry remain open.

## Portfolio robustness checks

The 60% equity endpoint comes from the 60/40 policy benchmark. The 65% endpoint comes from the provisional DGS10 rule. I use the band as a historical comparison. It grants no authority to allocate. The 12% annual volatility cap and 10% scenario loss stop are inherited pilot assumptions that require committee calibration. The 3% bills floor covers twelve months of payouts. The calendar-year loss rule still needs a loss definition, threshold and breach response from the CIO. Clearing these short-window stresses would leave that live-use condition open.

### Common selloff across portfolios

I applied the same one-month shocks of 0% bills, +2% notes, −4% investment-grade bonds and −15% global equity, and deducted 10 bp per dollar of one-way turnover from the benchmark. Weights are listed in that order.

| Mix | Weights | Net selloff return | 10% loss stop |
| --- | --- | ---: | --- |
| Policy benchmark | 0/0/40/60 | −10.60% | Breached |
| 60% equity with bills and credit | 3/0/37/60 | −10.48% | Breached |
| Selected allocation | 3/0/32/65 | −11.04% | Breached |
| Note-heavy comparison | 3/22/15/60 | −9.19% | Clears |

On the one-percentage-point grid, 1,286 allocations with 60%–65% equity passed the modeled baseline constraints and 6.50% return hurdle. Of those, 502 cleared the one-month loss stop. The note-heavy example illustrates the effect of replacing some credit exposure with notes in this shock. Its 3% bills weight still fails the sticky-inflation floor of 5%.

### Assumptions and model settings

I held the 3/0/32/65 mix fixed except for the rate-trigger row, which reruns the grid. The baseline uses five years and a 10 bp charge per dollar of one-way entry turnover. The annual fee in the cost row is hypothetical and applies multiplicatively to annual gross portfolio growth.

| Sensitivity | Baseline | Changed result | Decision implication |
| --- | --- | --- | --- |
| Global equity expected return, 8.00% → 7.30% | 6.90% five-year annualized net | 6.45% | Misses the 6.50% hurdle |
| Global equity volatility, 16% → 18% | 11.04% portfolio volatility | 12.32% | Breaches the 12% pilot cap |
| Projection window, 5 → 3 years | 6.9033% annualized net | 6.9021% | Illustrates entry-cost amortization. The mandate still uses five years. |
| Annual fee, 0 → 40 bp | 6.90% five-year annualized net | 6.48% | Misses the 6.50% hurdle |
| DGS10 trigger, 5.00% → 5.50%, at the same 5.24% observation | 3/0/32/65 at 6.90% | 3/0/25/72 at 7.11% | The equity cap no longer binds. The 72% result falls outside the comparison band. |

To reproduce the fixed-mix checks, compute one-way turnover as half the sum of absolute deviations from 0/0/40/60. Multiply one plus the weighted expected annual return by one minus the annual fee and by the Nth root of one minus entry cost, then subtract one. Use the sleeve volatilities and unchanged correlation matrix to rebuild covariance for the volatility check. The grid uses the constraints listed in the app. These checks make the baseline pass conditional on the assumptions and leave live deployment at 0%.

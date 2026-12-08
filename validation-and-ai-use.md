# Validation and AI use

## Sources and reuse

| Material input | Source and as-of date | Transformation and limitations |
| --- | --- | --- |
| CROX share price, projected cash flows, discount rates, and equity bridge | Frozen September 24, 2026 [Project 1 inputs](../crocs/inputs.json) and [model](../crocs/model.py) | Values are USD per share and dollar amounts are in USD millions. A common WACC adjustment adds the same number of percentage points to both cases. The price field is a scenario input. |
| Meridian asset-class inputs | [Project 2 training inputs](../project2/inputs.json) and [portfolio model](../project2/portfolio.py) | Return, volatility, and correlation assumptions drive the four-sleeve model. The portfolio baseline does not estimate CROX-specific expected return or covariance. |
| DGS10 | [ALFRED October 4, 2026 vintage](https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DGS10&vintage_date=2026-10-04&cosd=2026-09-20&coed=2026-10-04), October 1 observation of 5.24% | The saved historical replay triggers the 65% equity cap. The live admission path validates the vintage and excludes stale or ineligible observations. |
| Issuer limit and operating constraints | [Lab 13 mandate](https://github.com/JackRyan2424/Lab-13/blob/main/mandate-classification.md) | The proposed direct CROX position is limited to 8% assuming no other direct exposure. The screen still needs verified aggregate issuer exposure for decision use. |
| Operating evidence | [Q2 2026 release](https://investors.crocs.com/news-and-events/press-releases/press-release-details/2026/Crocs-Inc--Reports-Record-Second-Quarter-2026-Results-Raises-Full-Year-2026-Outlook/default.aspx) and [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1334036/000133403626000006/crox-20251231.htm) | Project 1 analyst summaries were checked against the reported year-over-year revenue, wholesale and gross-margin figures. The review considers only the frozen snapshot. |

## Known answer and cross-component test

Pending integrated results. Record the expected and actual outcomes and their decision effects.

## Locked Changed-Input Record

**Changed input:** CROX WACC adjustment from 0.00 to +1.00 percentage point.

**Held fixed:** CROX reference price of $123.44, proposed weight of 1.00% of the reserve, and the remaining valuation, Meridian allocation, and stress assumptions.

### Before-run prediction

Entering 1.00 in the WACC adjustment field adds 1 percentage point to both discount rates. The base WACC rises from 9.10% to 10.10%, and the downside WACC rises from 10.60% to 11.60%.

A higher WACC discounts Crocs’ future cash flows more heavily, so both the base and downside values fall, and the entry ceiling drops below $119.11. At the $123.44 reference price shown, Crocs still fails the price gate. The lower downside value also makes the projected losses with Crocs larger in both stress scenarios, reinforcing the decision to defer Crocs and keep the paper position at 0%.

**Before screenshot and pre-run commit:** Links pending.

**After screenshot, actual results, and reconciliation:** Pending the locked run.

## Generative AI and output validation

`ai_review.py::request_review` sends the frozen Project 1 operating evidence and the proposed two-quarter entry conditions to Purdue GenAI Studio. The model prioritizes a material operating uncertainty and proposes the next analyst question. The source statements are Project 1 analyst summaries of the [Q2 2026 Crocs release](https://investors.crocs.com/news-and-events/press-releases/press-release-details/2026/Crocs-Inc--Reports-Record-Second-Quarter-2026-Results-Raises-Full-Year-2026-Outlook/default.aspx) and [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1334036/000133403626000006/crox-20251231.htm).

`validate_review` requires the expected JSON fields and a verbatim match between the evidence ID and the quoted source statement. The analyst must separately accept the interpretation. A favorable quantitative screen with an incomplete review holds the paper position at 0%. An accepted review leaves numerical stops in force.

Guard check: a synthetic reply changed the HEYDUDE wholesale decline from 17.2% to 7.2%. The guard rejected the altered quote and accepted the exact source statement after correction. This fixture checks the guard. The actual response, student disposition, and documented challenge or correction from a live or admissible manual run remain pending.

## Cold run

Local replay verified December 8, 2026, on Windows with Python 3.12 and Streamlit 1.66.0 using dependencies installed from `project2/requirements.txt` into a temporary directory. The unrestricted dependency install resolved a network restriction on the first attempt. The integrated app reproduced the $119.11 price ceiling, −11.32% combined selloff and −10.04% sticky-inflation result at the default 1% position and zero WACC adjustment.

The four capstone tests, 17 reused Crocs tests, and five reused Meridian tests passed. Streamlit AppTest verified that the historical baseline renders, the Purdue credential form is available, and the baseline paper position is 0%. A local HTTP health check also passed. A fresh GitHub clone and reviewer-access verification are pending publication.

### Integrated screening evidence

- Historical baseline: the $123.44 CROX price exceeds the $119.11 ceiling. Replacing 1% of the equity fund with CROX takes the combined selloff from -11.04% to -11.32% and sticky inflation from -9.72% to -10.04%. See [executed output](../visible-output.md).
- Independent synthetic contradiction: a $70 price clears the $80 ceiling, but the proposed 4% stock weight moves the portfolio from a 9.143% stress loss to an 11.444% stress loss. The allocation remains 0%. A separate test rejects a nonpositive shared price. These are automated checks rather than the student’s Locked Changed-Input Record.
- The screen applies the more adverse of the CROX downside-implied shock and the equity shock, with a stock-price floor of zero. It assumes no other direct CROX exposure and uses the original Meridian volatility as a minimum screening check. CROX-specific covariance, liquidity, return assumptions and the operating evidence required for entry remain open.





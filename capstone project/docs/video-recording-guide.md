# Capstone video recording guide

Keep your face visible on camera. Before recording, check the finished app and make the recommendations in your own words. Open each video with these two statements, updating the AI disclosure to match what you actually used.

> I used OpenAI Codex to help integrate the models, test the app, and draft materials. The analysis and decision are mine.
>
> This project is for education only and is not investment advice.

If you demonstrate an actual Purdue review, mention the model and its role in the operating-evidence review. Keep credentials and private browser tabs out of the recording.

## Video 1 — How I built it with AI

Target 4:30. Assignment maximum 6:00.

| Time | Screen and talking points |
| --- | --- |
| 0:00–0:25 | Give both opening statements. Introduce the decision to test a Crocs position inside Meridian’s paper portfolio. |
| 0:25–1:30 | Show the two source folders. Explain what you reused from the Crocs valuation and the Meridian portfolio. Describe where the downside value enters the stress test. |
| 1:30–2:30 | Show the historical output. In your own words, explain how your view evolved when you compared valuation eligibility with the portfolio stress limits. |
| 2:30–3:45 | Show an actual AI response you reviewed, identify its source, and explain one challenge or correction and its effect. Record this segment after the review is complete. The altered-quote fixture can illustrate the guard separately. |
| 3:45–4:30 | Identify one decision you made yourself and one limitation you would investigate. |

## Video 2 — Technical walkthrough

Target 7:30. Assignment maximum 10:00.

| Time | Screen and talking points |
| --- | --- |
| 0:00–0:25 | Give both opening statements and show the README. |
| 0:25–1:20 | Launch from the capstone folder using the README. Use the saved October 5 replay and keep the default CROX price and weight. |
| 1:20–2:25 | Show how the saved ALFRED input activates the 65% equity cap. State both historical dates and distinguish the saved replay from an API fetch. |
| 2:25–4:00 | Open `crocs/model.py` and `integration.py`. Locate the base and downside values, entry ceiling, and portfolio stress calculation. Show how a 1% CROX position replaces 1 percentage point of global equity. |
| 4:00–5:15 | Show the independent synthetic contradiction test. Explain how the price gate passes while the loss stop blocks the allocation. |
| 5:15–6:15 | Show `ai_review.py`, the source-quote guard, analyst acceptance, and the review evidence download. Use actual Purdue or approved manual evidence if available. |
| 6:15–7:30 | Once the locked test is complete, show the pre-run commit, the before and after results, and the actual effect on the decision. Explain one remaining limitation. |

## Video 3 — Committee presentation

Target 5:30. Assignment maximum 8:00.

| Time | Screen and talking points |
| --- | --- |
| 0:00–0:35 | **Open with the live app running** and your camera visible. Give both opening statements. Lead with the draft ask to defer Crocs, continue Meridian’s paper pilot, and revise the system before decision use. |
| 0:35–1:45 | Show the October 5 Meridian replay and its 65% global equity, 32% investment-grade bonds, and 3% bills. Then show the September 24 Crocs valuation snapshot, the $123.44 price, and the $119.11 entry ceiling. |
| 1:45–3:15 | Show the proposed 1% CROX replacement. The combined selloff loss moves from 11.04% to 11.32%. Sticky inflation moves from a 9.72% loss to 10.04%, crossing the loss stop. Explain that the valuation stress is a hypothetical repricing. |
| 3:15–4:35 | State which evidence would reopen the position and which checks would have to clear before decision use. Cover operating evidence, stress stops, validated position risks, and the committee’s calendar-year loss rule. |
| 4:35–5:30 | Restate the final two-part ask in your own words after reviewing all evidence. |

## After recording

Use the actual upload durations and timestamps in the manifest. Upload each video to YouTube as Unlisted or Public and check playback and captions. Correct substantive transcript errors and replace the three transcript placeholders with the actual spoken text.


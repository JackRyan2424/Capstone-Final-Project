# When a cheaper stock still has to pass the portfolio test

I used OpenAI Codex to integrate the Crocs and Meridian models, test the application, and draft this post. I used Purdue GenAI Studio to review Crocs operating evidence. The analysis and decision are mine.

This project is for education only and is not investment advice.

A stock can look attractive in a valuation model and still be a poor fit for a particular portfolio. My capstone starts with a concrete version of that problem. Should the Meridian Foundation replace part of its global equity fund with Crocs in a paper portfolio? The foundation has quarterly payouts to cover, a turnover limit, and stress stops. A stock recommendation has to survive those constraints before it can become an allocation recommendation.

The app joins two earlier projects. The first valued Crocs with a discounted cash flow model that separately forecast Crocs Brand and HEYDUDE. The second compared reserve allocations for Meridian using a Treasury yield rule, payout coverage, turnover, and portfolio stress tests. I reused the valuation and allocation calculations and connected them through a proposed stock position. The value that crosses between the two models is the price in the Crocs downside case. The app translates that value into a percentage loss at the selected reference price and uses it in the portfolio stress test.

## Start with the reserve

In the saved October 5, 2026 example, Meridian’s prior-day Treasury vintage showed a 5.24% yield. That triggered a 65% equity cap under the pilot rule. The constrained candidate put 65% in global equity, 32% in investment-grade bonds, and 3% in Treasury bills. Its modeled five-year annualized return after entry costs was 6.90%, above its 6.50% hurdle based on assumed inflation. Its annual volatility was 11.04%, below the 12% baseline cap.

The stress tests gave the committee a different view. With global equities and credit both falling, the candidate lost 11.04%, crossing the 10% loss stop. The sticky-inflation case lost 9.72% and breached tighter volatility and Treasury bill limits. That evidence supported the original Project 2 recommendation to test the allocation on paper with zero live deployment.

## Test a specific replacement

The Crocs valuation snapshot was dated September 24, 2026. The base case was $148.89 per share and the downside case was $69.83. A purchase rule requiring a 20% discount to the base value produced an entry ceiling of $119.11. The saved reference price was $123.44, so it failed the price gate.

I also tested what happens to the reserve if one percentage point of the portfolio moves from the global equity fund into Crocs. This keeps the total equity weight and the Treasury bill position fixed. The app applies the more adverse of the broad equity shock and the stock’s downside-implied loss. This is a deliberately conservative repricing assumption. It has no estimated probability or timetable, and the app does not infer Crocs’ expected return or volatility from the DCF.

In the historical replay, the 1% replacement deepened the combined selloff loss from 11.04% to 11.32%. It also moved the sticky-inflation loss from 9.72% to 10.04%. The loss changes are small relative to the whole portfolio, but the second one crosses a rule the committee would actually act on. The draft action is to defer Crocs and continue the existing Meridian paper pilot. [Executed baseline](../visible-output.md)

## Make the decision auditable

I used an independent synthetic case to test whether the two parts could disagree. The stock passed the valuation gate in that fixture. The original portfolio was inside its loss limit. Adding the stock pushed the stress loss through the stop, and the app held the stock allocation at zero. The test checks the actual handoff from corporate analysis to a portfolio decision.

The app also has a Purdue GenAI Studio review step for the operating thesis. It asks the model to prioritize an uncertainty and formulate one question to take to the next earnings review. For example, weaker HEYDUDE wholesale sales invite a question about the role of retailer inventory versus sustained weakness in demand. The app requires a matching source quote, and the analyst must judge whether the interpretation follows from the evidence. A test with an altered wholesale figure was rejected. An accepted review leaves the portfolio stops in force. In the live review, Purdue quoted the correct figures and asked whether HEYDUDE would clear its revenue threshold in the next quarter. I left that question unaccepted. The revised question examines two quarters and asks what channel evidence would distinguish restocking from stronger demand. [Validation record](validation-and-ai-use.md)

## What would change the decision

I would ask the committee to revise the system before using it to make decisions. A refreshed valuation and two quarters of operating evidence could justify reopening the Crocs question. The proposed portfolio would still need to clear the stress limits. A live allocation would also require validated position-level liquidity and risk data, aggregate issuer exposure, and a defined calendar-year loss policy. Those conditions give the committee a way to revisit the decision when the evidence changes.

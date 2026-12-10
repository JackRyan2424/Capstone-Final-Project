# Capstone — Integrated Financial Analysis System

I used OpenAI Codex to integrate and test the app and draft the project materials. I used Purdue GenAI Studio to review Crocs operating evidence. The analysis and decision are mine.

This project is for education only and is not investment advice.

## Working committee question

Should Meridian replace part of its global equity index allocation with Crocs in a paper portfolio? Should the committee approve, revise, defer, or reject the integrated system for decision use?

## Reused source

- `project2/` contains the reused Meridian portfolio and ALFRED logic, training inputs, and dependency file. The integrated Streamlit entry point is `app.py` alongside this README.
- `crocs/` contains the unchanged Project 1 valuation model, inputs, and tests.
- `docs/` contains the capstone submission drafts.

After downloading the repository, open a shell in its `capstone project` folder, where this README and `app.py` are located. Use Python 3.11 or newer and run:

```powershell
python -m pip install -r project2/requirements.txt
python -m unittest -v test_integration test_ai_review
python -m streamlit run app.py
```

Use the saved October 5, 2026 replay and set the WACC adjustment to 0.00 and leave the CROX price and weight at their defaults to reproduce the historical baseline. The proposed 1% holding is funded from the global equity sleeve. The CROX valuation starts from its September 24, 2026 model snapshot. The WACC adjustment adds the same number of percentage points to both valuation cases and defaults to 0.00. Set it to +1.00 percentage point to reproduce the after screenshot.

See [visible output](visible-output.md) and the [validation record](docs/validation-and-ai-use.md). Conditional paper screening requires further review of CROX liquidity, expected return, volatility, issuer exposure and operating evidence. The calendar-year loss rule remains unresolved.


## Purdue operating evidence review

For local use, enter the Purdue API key and model ID in the review form with a masked API key field. Alternatively, set `GENAI_API_KEY` and `GENAI_MODEL` in the shell that launches Streamlit and leave the form fields blank. Use a model available in your Purdue account. The [RCAC API guide](https://docs.rcac.purdue.edu/services/genai/api/) explains how to obtain the key and model ID.

In **Operating evidence review**, request a Purdue review. If the API fails, use the displayed prompt verbatim in the permitted manual route, then paste the model identifier and exact reply and click **Validate pasted reply**. Compare the quoted evidence with the source and judge the interpretation before accepting it. Download the review evidence for the validation record. The quote check verifies attribution, while the analyst judges whether the proposed uncertainty and follow-up question are supported.

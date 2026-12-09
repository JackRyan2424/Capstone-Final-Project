"""Purdue GenAI Studio review of the frozen Project 1 operating evidence."""

import json
import os
from urllib.request import Request, urlopen


ENDPOINT = "https://genai.rcac.purdue.edu/api/chat/completions"
EVIDENCE = {
    "Q2_BRANDS": "In Q2 2026, Crocs Brand revenue grew 4.3% and HEYDUDE revenue fell 5.7%.",
    "Q2_WHOLESALE": "In Q2 2026, HEYDUDE wholesale revenue fell 17.2%.",
    "Q2_MARGIN": "In Q2 2026, gross margin fell to 59.4% from 61.7%.",
    "FY25_HEYDUDE": "In FY2025, HEYDUDE revenue fell 13.3%.",
}
PROMPT = """You are reviewing the CROX operating thesis for Meridian's paper pilot.
The analyst's historical entry rule requires two subsequent reported quarters of
Crocs Brand growth of at least 2%, HEYDUDE revenue declining no more than 5%, and
gross margin of at least 57%. The supplied evidence does not cover those future
quarters. The numerical portfolio decision is handled separately.

Compare the evidence and choose the single most decision-relevant operating
uncertainty to investigate next. Explain which potential explanation the next
report should help distinguish, and turn that into one concrete analyst question.
Use only the supplied evidence. Do not invent facts, prices, weights, or recommend
trades. Return plain JSON with exactly four string keys: evidence_id, quote,
uncertainty, question. Copy quote verbatim from the chosen evidence record.
Keep uncertainty and question to one short sentence each.

Frozen Project 1 evidence (analyst summaries of reported results):
""" + json.dumps(EVIDENCE, ensure_ascii=False, indent=2)


def validate_review(raw):
    """Require a bounded response and a quote that matches its source record."""
    if not isinstance(raw, str) or len(raw) > 4000:
        raise ValueError("Review must be text with at most 4,000 characters.")
    try:
        review = json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError("Review must be a plain JSON object.") from None
    keys = {"evidence_id", "quote", "uncertainty", "question"}
    if not isinstance(review, dict) or review.keys() != keys:
        raise ValueError("Review must contain exactly the four requested fields.")
    if any(not isinstance(value, str) or not value.strip() for value in review.values()):
        raise ValueError("Every review field must be nonempty text.")
    if EVIDENCE.get(review["evidence_id"]) != review["quote"]:
        raise ValueError("The evidence ID and verbatim quote do not match the frozen source.")
    if any(len(review[key]) > 280 or "\n" in review[key] for key in ("uncertainty", "question")):
        raise ValueError("The uncertainty and question must each fit on one short line.")
    if not review["question"].strip().endswith("?"):
        raise ValueError("The analyst question must end with a question mark.")
    return review


def request_review(api_key=None, model_id=None):
    """Call Purdue with the fixed prompt and return the reported model and raw reply."""
    key = (api_key or os.environ.get("GENAI_API_KEY", "")).strip()
    model = (model_id or os.environ.get("GENAI_MODEL", "")).strip()
    if not key or not model:
        raise ValueError("Enter an API key and model ID, or set the corresponding environment variables first.")
    body = {"model": model, "messages": [{"role": "user", "content": PROMPT}], "stream": False}
    request = Request(
        ENDPOINT, data=json.dumps(body).encode("utf-8"), method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=60) as response:
            data = json.loads(response.read(65537))
        raw = data["choices"][0]["message"]["content"]
        if not isinstance(raw, str) or len(raw) > 4000:
            raise ValueError
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        raise ValueError("Purdue did not return a usable review. Check your model and access or use the manual route.") from None
    return data.get("model") or model, raw



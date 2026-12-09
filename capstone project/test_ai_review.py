import json
import unittest
from unittest.mock import patch

from ai_review import EVIDENCE, validate_review, request_review


class ReviewTests(unittest.TestCase):
    def test_source_quote_must_match_before_review(self):
        review = {
            "evidence_id": "Q2_WHOLESALE",
            "quote": "In Q2 2026, HEYDUDE wholesale revenue fell 7.2%.",
            "uncertainty": "The next report should clarify whether weak wholesale sales reflect retailer inventory changes.",
            "question": "What evidence would distinguish retailer inventory adjustments from sustained demand weakness?",
        }
        with self.assertRaisesRegex(ValueError, "verbatim quote"):
            validate_review(json.dumps(review))

        review["quote"] = EVIDENCE["Q2_WHOLESALE"]
        self.assertEqual(validate_review(json.dumps(review)), review)

    def test_missing_credentials_do_not_call_purdue(self):
        with patch.dict("os.environ", {"GENAI_API_KEY": "", "GENAI_MODEL": ""}):
            with patch("ai_review.urlopen") as call:
                with self.assertRaisesRegex(ValueError, "environment variables"):
                    request_review()
                call.assert_not_called()


if __name__ == "__main__":
    unittest.main()


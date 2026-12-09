import unittest

from integration import screen_overlay


class OverlayTests(unittest.TestCase):
    def test_valuation_pass_cannot_override_portfolio_stop(self):
        # Independent synthetic fixture, unrelated to the student's locked case.
        result = screen_overlay(
            70, 100, 20, (0.03, 0, 0.37, 0.60), 0.04,
            (0, 0, 0.40, 0.60),
            {"Synthetic selloff": ((0, 0, -0.02, -0.14), 0.12, 0.03, 10)},
            baseline_passes=True, signal_admitted=True, baseline_volatility=0.10,
        )
        self.assertTrue(result["price_passes"])
        self.assertAlmostEqual(result["turnover"], 0.07)
        _, before, after, stops = result["scenarios"][0]
        self.assertAlmostEqual(before, -0.09143)
        self.assertAlmostEqual(after, -0.11444142857142857)
        self.assertEqual(stops, ["loss reaches 10%"])
        self.assertEqual(result["paper_weight"], 0)

    def test_invalid_shared_price_stops_analysis(self):
        with self.assertRaises(ValueError):
            screen_overlay(0, 100, 20, (), 0.04, (), {}, True, True, 0.10)


if __name__ == "__main__":
    unittest.main()



"""Test a CROX replacement within Meridian's global equity allocation."""
from math import isfinite


def screen_overlay(price, base_value, downside_value, weights, requested_weight,
                   benchmark, stress_cases, baseline_passes, signal_admitted, baseline_volatility):
    if not all(isfinite(value) for value in (price, base_value, downside_value, requested_weight)):
        raise ValueError("Enter finite price, valuation and position inputs.")
    if price <= 0 or base_value <= 0 or downside_value > base_value:
        raise ValueError("Require a positive price and base value, with downside at or below base.")

    entry_ceiling = 0.80 * base_value
    price_passes = price <= entry_ceiling
    downside_shock = max(-1.0, min(0.0, downside_value / price - 1))
    issuer_passes = 0 < requested_weight <= min(0.08, weights[3])
    if not issuer_passes:
        raise ValueError("Test a positive position within the equity sleeve and the 8% issuer limit.")

    before_turnover = sum(abs(w - b) for w, b in zip(weights, benchmark)) / 2
    after_weights = (*weights[:3], weights[3] - requested_weight, requested_weight)
    after_turnover = sum(abs(w - b) for w, b in zip(after_weights, (*benchmark, 0))) / 2
    reasons = []
    if not price_passes:
        reasons.append("CROX price exceeds its entry ceiling")
    if not signal_admitted:
        reasons.append("Meridian rate input or valuation date is ineligible")
    if not baseline_passes:
        reasons.append("Meridian baseline mandate fails")
    if after_turnover > 0.25 + 1e-12:
        reasons.append("Proposed turnover exceeds 25%")

    scenarios = []
    for name, (shocks, vol_cap, bills_floor, cost_bps) in stress_cases.items():
        before = sum(w * s for w, s in zip(weights, shocks)) - before_turnover * cost_bps / 10_000
        crox_shock = min(downside_shock, shocks[3])
        after = (sum(w * s for w, s in zip(after_weights, (*shocks, crox_shock)))
                 - after_turnover * cost_bps / 10_000)
        stops = []
        if after <= -0.10:
            stops.append("loss reaches 10%")
        if baseline_volatility > vol_cap:
            stops.append("baseline volatility cap")
        if weights[0] < bills_floor:
            stops.append("bills floor")
        if stops:
            reasons.append(f"{name}: {', '.join(stops)}")
        scenarios.append((name, before, after, stops))

    return {
        "entry_ceiling": entry_ceiling,
        "price_passes": price_passes,
        "downside_shock": downside_shock,
        "turnover": after_turnover,
        "scenarios": scenarios,
        "reasons": reasons,
        "paper_weight": 0.0 if reasons else requested_weight,
    }



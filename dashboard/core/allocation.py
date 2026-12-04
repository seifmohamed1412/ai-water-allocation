
"""Dashboard adapter for the project's authoritative water optimizer.

The allocation algorithms remain in src/water_prediction/optimize.py.
This module only adapts their reports for the dashboard.
"""

import sys
from pathlib import Path

# Project root: ai-water-allocation/
PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.water_prediction import optimize as user_optimizer


SCENARIOS = {
    "full": 1.0,
    "normal": 0.80,
    "drought": 0.50,
}

HIGH_MM = 6
MEDIUM_MM = 4


def priority(ir_mm):
    """Use exactly the thresholds in the project's optimizer."""
    if ir_mm >= HIGH_MM:
        return "High"
    if ir_mm >= MEDIUM_MM:
        return "Medium"
    return "Low"


def _empty_report(available, method):
    """Return a valid empty dashboard report without calling the optimizer."""
    available = float(available)

    return {
        "method": method,
        "scenario_budget_L": round(available, 2),
        "available_L": round(available, 2),
        "total_required_L": 0.0,
        "total_allocated_L": 0.0,
        "water_deficit_L": 0.0,
        "water_deficit_pct": 0.0,
        "unmet_L": 0.0,
        "total_cost_EGP": None,
        "cost_model": user_optimizer.get_cost_metadata(),
        "fields": {},
    }


def _adapt_report(report, method):
    """Add dashboard-compatible fields without changing allocation results."""
    adapted = dict(report)
    adapted["fields"] = {}

    for name, original in report["fields"].items():
        field = dict(original)

        field["priority"] = field.get(
            "priority",
            priority(field["ir_mm_day"]),
        )

        # The traditional method does not calculate serving times.
        field.setdefault("irrigation_time", None)

        # Keep the existing dashboard's field structure.
        adapted["fields"][name] = field

    adapted["available_L"] = adapted["scenario_budget_L"]

    # Compatibility alias for existing templates while they are updated.
    adapted["unmet_L"] = adapted["water_deficit_L"]

    return adapted


def allocate(fields, available):
    """Run the project's weighted progressive-filling allocation."""
    if not fields:
        return _empty_report(available, "weighted_progressive_filling")

    report = user_optimizer.allocate(
        [dict(field) for field in fields],
        available,
    )

    user_optimizer.validate_allocation_report(report)

    return _adapt_report(report, "weighted_progressive_filling")


def traditional(fields, available):
    """Run the project's traditional uniform-depth allocation."""
    if not fields:
        return _empty_report(available, "traditional_uniform")

    report = user_optimizer.allocate_traditional(
        [dict(field) for field in fields],
        available,
    )

    user_optimizer.validate_allocation_report(report)

    return _adapt_report(report, "traditional_uniform")


def scenario_metrics(report):
    """Calculate comparison metrics from an actual allocation report."""
    rows = [
        field
        for field in report["fields"].values()
        if field["required_L"] > 0
    ]

    high_fields = [
        field
        for field in rows
        if field["priority"] == "High"
    ]

    high_required = sum(
        field["required_L"]
        for field in high_fields
    )

    high_allocated = sum(
        field["allocated_L"]
        for field in high_fields
    )

    high_met = (
        min(high_allocated / high_required * 100, 100.0)
        if high_required > 0
        else None
    )

    worst_met = min(
        (field["fulfilment_pct"] for field in rows),
        default=None,
    )

    fully_met = sum(
        field["fulfilment_pct"] >= 99.95
        for field in rows
    )

    return {
        "high_met": high_met,
        "worst_met": worst_met,
        "full_fields": fully_met,
        "water_deficit_L": report["water_deficit_L"],
    }

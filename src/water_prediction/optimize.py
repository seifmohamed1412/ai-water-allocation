
import argparse
import json
import math
from pathlib import Path

import joblib
import numpy as np
import pandas as pd


# ============================================================
# PATHS
# ============================================================

ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    ROOT / "models" / "water_prediction"
    / "water_requirement_model.joblib"
)

DEFAULT_INPUT = (
    ROOT / "data" / "processed" / "irrigation"
    / "optimizer_input.csv"
)

REPORT_DIR = ROOT / "reports" / "irrigation"


# ============================================================
# IRRIGATION COST CONFIGURATION
# ============================================================

# Supported sources:
# "unknown", "electric", "diesel", "gravity"

COST_CONFIG = {
    "source": "unknown",

    # Electric pump
    "pumping_head_m": None,
    "pump_efficiency": None,
    "electricity_tariff_egp_kwh": None,

    # Diesel pump
    "diesel_price_egp_litre": None,
    "diesel_consumption_litre_per_m3": None,

    # Optional water purchase cost
    "water_price_egp_m3": None,
}


def calculate_pumping_cost(volume_litres):
    """
    Estimate pumping cost in EGP.

    Returns None when the required configuration is unavailable.

    Electric:
        Hydraulic energy formula.

    Diesel:
        Fuel consumption per cubic metre.

    Gravity:
        Zero pumping energy cost.

    Optional water purchase cost can be added independently.
    """

    volume_litres = float(volume_litres)

    if not np.isfinite(volume_litres) or volume_litres < 0:
        raise ValueError(
            "Water volume must be non-negative and finite."
        )

    volume_m3 = volume_litres / 1000
    source = COST_CONFIG["source"]

    if source == "unknown":
        return None

    if source == "electric":

        head = COST_CONFIG["pumping_head_m"]
        efficiency = COST_CONFIG["pump_efficiency"]
        tariff = COST_CONFIG["electricity_tariff_egp_kwh"]

        if head is None or efficiency is None or tariff is None:
            return None

        head = float(head)
        efficiency = float(efficiency)
        tariff = float(tariff)

        if (
            not np.isfinite(head)
            or not np.isfinite(efficiency)
            or not np.isfinite(tariff)
        ):
            raise ValueError("Electric pump parameters must be finite.")

        if head < 0:
            raise ValueError("Pumping head cannot be negative.")

        if not 0 < efficiency <= 1:
            raise ValueError(
                "Pump efficiency must be greater than 0 and at most 1."
            )

        if tariff < 0:
            raise ValueError("Electricity tariff cannot be negative.")

        # Hydraulic energy converted to kWh.
        energy_kwh = (
            1000 * 9.81 * head * volume_m3
        ) / (3_600_000 * efficiency)

        pumping_cost = energy_kwh * tariff

    elif source == "diesel":

        consumption = COST_CONFIG[
            "diesel_consumption_litre_per_m3"
        ]

        diesel_price = COST_CONFIG["diesel_price_egp_litre"]

        if consumption is None or diesel_price is None:
            return None

        consumption = float(consumption)
        diesel_price = float(diesel_price)

        if (
            not np.isfinite(consumption)
            or not np.isfinite(diesel_price)
        ):
            raise ValueError("Diesel parameters must be finite.")

        if consumption < 0 or diesel_price < 0:
            raise ValueError(
                "Diesel consumption and price cannot be negative."
            )

        fuel_litres = volume_m3 * consumption
        pumping_cost = fuel_litres * diesel_price

    elif source == "gravity":

        # No mechanical pumping energy is assumed.
        pumping_cost = 0.0

    else:
        raise ValueError(
            f"Unsupported water source: {source}"
        )

    # Optional water purchase cost.
    water_price = COST_CONFIG["water_price_egp_m3"]

    if water_price is not None:

        water_price = float(water_price)

        if not np.isfinite(water_price) or water_price < 0:
            raise ValueError(
                "Water purchase price must be finite and non-negative."
            )

        pumping_cost += volume_m3 * water_price

    return round(pumping_cost, 2)


def get_cost_metadata():
    """Return cost configuration information for reports."""

    return {
        "source": COST_CONFIG["source"],
        "available": calculate_pumping_cost(0) is not None,
        "currency": "EGP",
        "cost_scope": (
            "Estimated pumping cost, plus optional water purchase cost"
        ),
        "configuration": COST_CONFIG.copy(),
    }


# ============================================================
# CONSTANTS
# ============================================================

TIME_SLOTS = [
    "06:00", "06:30", "07:00", "07:30", "08:00",
    "08:30", "09:00", "09:30", "10:00", "10:30"
]

CROP_COLUMNS = {
    "crop_cotton": "cotton",
    "crop_maize": "maize",
    "crop_potato": "potato",
    "crop_rice": "rice",
    "crop_tomato": "tomato",
    "crop_wheat": "wheat",
}


# ============================================================
# LOAD FIELDS AND PREDICT WATER REQUIREMENTS
# ============================================================

def load_fields(input_path):

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}"
        )

    if not input_path.exists():
        raise FileNotFoundError(
            f"Input CSV not found: {input_path}"
        )

    bundle = joblib.load(MODEL_PATH)

    model = bundle["model"]
    features = bundle["features"]

    df = pd.read_csv(input_path)

    if df.empty:
        raise ValueError("Optimizer input CSV is empty.")

    required_metadata = ["name", "area_m2"]

    missing_metadata = [
        col for col in required_metadata
        if col not in df.columns
    ]

    if missing_metadata:
        raise ValueError(
            f"Missing field information: {missing_metadata}"
        )

    missing_features = [
        col for col in features
        if col not in df.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing model features: {missing_features}"
        )

    # Normalize names before checking uniqueness.
    if df["name"].isna().any():
        raise ValueError("Field names must be present.")

    df["name"] = df["name"].astype(str).str.strip()

    if (df["name"] == "").any():
        raise ValueError("Field names cannot be empty.")

    if df["name"].duplicated().any():
        raise ValueError(
            "Field names must be unique after normalization."
        )

    # Validate field areas.
    df["area_m2"] = pd.to_numeric(
        df["area_m2"], errors="raise"
    )

    if (
        not np.isfinite(df["area_m2"]).all()
        or (df["area_m2"] <= 0).any()
    ):
        raise ValueError(
            "Field areas must be positive finite numbers."
        )

    # Validate model features.
    X = df[features].copy()

    for col in features:
        X[col] = pd.to_numeric(X[col], errors="raise")

    if not np.isfinite(X.to_numpy(dtype=float)).all():
        raise ValueError(
            "Model features contain missing or infinite values."
        )

    # Validate crop encoding.
    crop_cols = list(CROP_COLUMNS.keys())

    missing_crop_cols = [
        col for col in crop_cols
        if col not in X.columns
    ]

    if missing_crop_cols:
        raise ValueError(
            f"Missing crop encoding columns: {missing_crop_cols}"
        )

    crop_values = X[crop_cols]

    if not crop_values.isin([0, 1]).all().all():
        raise ValueError(
            "Crop encoding columns must contain only 0 or 1."
        )

    if not (crop_values.sum(axis=1) == 1).all():
        raise ValueError(
            "Each field must have exactly one active crop."
        )

    # Predict daily irrigation requirement.
    predictions = np.maximum(
        model.predict(X), 0
    )

    if not np.isfinite(predictions).all():
        raise ValueError(
            "Model returned invalid predictions."
        )

    df["predicted_IR_mm_day"] = predictions

    fields = []

    for _, row in df.iterrows():

        active_crop = [
            col for col in crop_cols
            if row[col] == 1
        ][0]

        fields.append({
            "name": row["name"],
            "area_m2": float(row["area_m2"]),
            "crop": CROP_COLUMNS[active_crop],
            "ir_mm": float(row["predicted_IR_mm_day"]),
        })

    return fields


# ============================================================
# SHARED VALIDATION
# ============================================================

def validate_fields(fields):

    if not fields:
        raise ValueError("At least one field is required.")

    names = set()

    for field in fields:

        name = str(field["name"])

        if name in names:
            raise ValueError(
                f"Duplicate field name: {name}"
            )

        names.add(name)

        area = float(field["area_m2"])
        ir = float(field["ir_mm"])

        if not np.isfinite(area) or area <= 0:
            raise ValueError(
                f"{name}: area must be positive and finite."
            )

        if not np.isfinite(ir) or ir < 0:
            raise ValueError(
                f"{name}: irrigation requirement must be "
                "non-negative and finite."
            )

        if "crop" not in field:
            raise ValueError(
                f"{name}: crop information is missing."
            )


def validate_budget(available_litres):

    available_litres = float(available_litres)

    if (
        not np.isfinite(available_litres)
        or available_litres < 0
    ):
        raise ValueError(
            "Available water must be a non-negative finite number."
        )

    return available_litres


def calculate_totals(allocation):

    total_required = sum(
        item["required_L"]
        for item in allocation.values()
    )

    total_allocated = sum(
        item["allocated_L"]
        for item in allocation.values()
    )

    water_deficit = max(
        total_required - total_allocated, 0
    )

    costs = [
        item["cost_EGP"]
        for item in allocation.values()
    ]

    # Do not report a misleading total if any cost is unknown.
    if any(cost is None for cost in costs):
        total_cost = None
    else:
        total_cost = round(sum(costs), 2)

    return {
        "total_required_L": round(total_required, 2),
        "total_allocated_L": round(total_allocated, 2),
        "water_deficit_L": round(water_deficit, 2),
        "water_deficit_pct": (
            round(water_deficit / total_required * 100, 1)
            if total_required > 0 else 0
        ),
        "total_cost_EGP": total_cost,
    }


# ============================================================
# WEIGHTED PROGRESSIVE-FILLING ALLOCATION
# ============================================================

def allocate(fields, available_litres):

    validate_fields(fields)
    available_litres = validate_budget(available_litres)

    prepared = []

    for field in fields:

        name = str(field["name"])
        area = float(field["area_m2"])
        ir = float(field["ir_mm"])

        # Demand-based priority weights.
        if ir >= 6:
            priority = "High"
            weight = 3

        elif ir >= 4:
            priority = "Medium"
            weight = 2

        else:
            priority = "Low"
            weight = 1

        required_cents = int(
            round(ir * area * 100)
        )

        prepared.append({
            "name": name,
            "area_m2": area,
            "crop": field["crop"],
            "ir_mm": ir,
            "priority": priority,
            "weight": weight,
            "required_cents": required_cents,
        })

    total_required_cents = sum(
        field["required_cents"]
        for field in prepared
    )

    # Round available water down to avoid exceeding supply.
    budget_cents = int(
        np.floor(available_litres * 100 + 1e-9)
    )

    budget_cents = min(
        budget_cents,
        total_required_cents
    )

    allocated_cents = {
        field["name"]: 0
        for field in prepared
    }

    # Case 1: Enough water for every field.
    if budget_cents >= total_required_cents:

        for field in prepared:
            allocated_cents[field["name"]] = (
                field["required_cents"]
            )

    # Case 2: Insufficient water.
    elif budget_cents > 0 and total_required_cents > 0:

        # Find weighted irrigation-depth multiplier.
        low = 0.0

        high = max(
            field["ir_mm"] / field["weight"]
            for field in prepared
        )

        budget_litres = budget_cents / 100

        for _ in range(100):

            multiplier = (low + high) / 2

            total_allocation = sum(
                min(
                    field["ir_mm"],
                    multiplier * field["weight"]
                ) * field["area_m2"]
                for field in prepared
            )

            if total_allocation < budget_litres:
                low = multiplier
            else:
                high = multiplier

        multiplier = (low + high) / 2

        # Convert provisional allocations into cents.
        fractions = []

        for field in prepared:

            raw_cents = min(
                field["ir_mm"],
                multiplier * field["weight"]
            ) * field["area_m2"] * 100

            raw_cents = min(
                raw_cents,
                field["required_cents"]
            )

            whole_cents = int(
                np.floor(raw_cents + 1e-9)
            )

            allocated_cents[field["name"]] = whole_cents

            fractions.append({
                "name": field["name"],
                "fraction": raw_cents - whole_cents,
                "weight": field["weight"],
            })

        # Distribute remaining cents while respecting field limits.
        remaining_cents = (
            budget_cents - sum(allocated_cents.values())
        )

        fractions.sort(
            key=lambda item: (
                item["fraction"],
                item["weight"],
                item["name"],
            ),
            reverse=True,
        )

        while remaining_cents > 0:

            distributed = False

            for item in fractions:

                name = item["name"]

                required = next(
                    field["required_cents"]
                    for field in prepared
                    if field["name"] == name
                )

                if allocated_cents[name] < required:

                    allocated_cents[name] += 1
                    remaining_cents -= 1
                    distributed = True

                    if remaining_cents == 0:
                        break

            if not distributed:
                break

    # Generate report.
    ranked = sorted(
        prepared,
        key=lambda field: field["ir_mm"],
        reverse=True,
    )

    allocation = {}

    for rank, field in enumerate(ranked):

        name = field["name"]

        required = field["required_cents"] / 100
        allocated = allocated_cents[name] / 100

        fulfilment = (
            round(allocated / required * 100, 1)
            if required > 0 else 100.0
        )

        allocation[name] = {
            "ir_mm_day": round(field["ir_mm"], 4),
            "area_m2": field["area_m2"],
            "crop": field["crop"],
            "required_L": round(required, 2),
            "allocated_L": round(allocated, 2),
            "fulfilment_pct": fulfilment,
            "irrigation_time": TIME_SLOTS[
                min(rank, len(TIME_SLOTS) - 1)
            ],
            "cost_EGP": calculate_pumping_cost(allocated),
            "priority": field["priority"],
            "priority_weight": field["weight"],
        }

    totals = calculate_totals(allocation)

    return {
        "method": "weighted_progressive_filling",
        "scenario_budget_L": round(available_litres, 2),
        **totals,
        "cost_model": get_cost_metadata(),
        "fields": allocation,
    }


# ============================================================
# TRADITIONAL UNIFORM-DEPTH ALLOCATION
# ============================================================

def allocate_traditional(fields, available_litres):

    validate_fields(fields)
    available_litres = validate_budget(available_litres)

    total_required = sum(
        field["ir_mm"] * field["area_m2"]
        for field in fields
    )

    budget_cents = int(
        np.floor(available_litres * 100 + 1e-9)
    )

    total_required_cents = int(
        round(total_required * 100)
    )

    budget_cents = min(
        budget_cents,
        total_required_cents
    )

    budget = budget_cents / 100

    # Find the uniform irrigation depth.
    low = 0.0

    high = max(
        field["ir_mm"]
        for field in fields
    )

    for _ in range(100):

        depth = (low + high) / 2

        allocated = sum(
            min(
                field["ir_mm"],
                depth
            ) * field["area_m2"]
            for field in fields
        )

        if allocated < budget:
            low = depth
        else:
            high = depth

    uniform_depth = (low + high) / 2

    # Calculate provisional allocations.
    allocation_cents = {}
    fractions = {}

    for field in fields:

        name = field["name"]

        required_cents = int(
            round(
                field["ir_mm"] * field["area_m2"] * 100
            )
        )

        raw_cents = min(
            field["ir_mm"],
            uniform_depth
        ) * field["area_m2"] * 100

        raw_cents = min(
            raw_cents,
            required_cents
        )

        whole_cents = int(
            np.floor(raw_cents + 1e-9)
        )

        allocation_cents[name] = whole_cents
        fractions[name] = raw_cents - whole_cents

    # Distribute remaining cents without exceeding budget.
    remaining_cents = (
        budget_cents - sum(allocation_cents.values())
    )

    ranked_fields = sorted(
        fields,
        key=lambda field: (
            fractions[field["name"]],
            field["name"],
        ),
        reverse=True,
    )

    while remaining_cents > 0:

        distributed = False

        for field in ranked_fields:

            name = field["name"]

            required_cents = int(
                round(
                    field["ir_mm"] * field["area_m2"] * 100
                )
            )

            if allocation_cents[name] < required_cents:

                allocation_cents[name] += 1
                remaining_cents -= 1
                distributed = True

                if remaining_cents == 0:
                    break

        if not distributed:
            break

    allocation = {}

    for field in fields:

        name = field["name"]

        required = (
            field["ir_mm"] * field["area_m2"]
        )

        allocated = allocation_cents[name] / 100

        fulfilment = (
            round(allocated / required * 100, 1)
            if required > 0 else 100.0
        )

        allocation[name] = {
            "ir_mm_day": round(field["ir_mm"], 4),
            "area_m2": field["area_m2"],
            "crop": field["crop"],
            "required_L": round(required, 2),
            "allocated_L": round(allocated, 2),
            "fulfilment_pct": fulfilment,
            "cost_EGP": calculate_pumping_cost(allocated),
        }

    totals = calculate_totals(allocation)

    return {
        "method": "traditional_uniform",
        "uniform_depth_mm": round(uniform_depth, 4),
        "scenario_budget_L": round(available_litres, 2),
        **totals,
        "cost_model": get_cost_metadata(),
        "fields": allocation,
    }


# ============================================================
# MATHEMATICAL VALIDATION
# ============================================================

def validate_allocation_report(report):

    budget = report["scenario_budget_L"]
    total_required = report["total_required_L"]
    total_allocated = report["total_allocated_L"]
    reported_deficit = report["water_deficit_L"]
    field_allocations = report["fields"]

    values = [
        budget,
        total_required,
        total_allocated,
        reported_deficit,
    ]

    if not all(np.isfinite(value) for value in values):
        raise ValueError(
            "Allocation report contains invalid numbers."
        )

    if budget < 0:
        raise ValueError(
            "Available water cannot be negative."
        )

    for name, field in field_allocations.items():

        required = field["required_L"]
        allocated = field["allocated_L"]

        if not np.isfinite(required) or not np.isfinite(allocated):
            raise AssertionError(
                f"{name}: invalid allocation numbers."
            )

        if allocated < 0:
            raise AssertionError(
                f"{name}: negative allocation ({allocated} L)."
            )

        if allocated > required + 0.001:
            raise AssertionError(
                f"{name}: allocated {allocated} L but requires "
                f"only {required} L."
            )

        cost = field["cost_EGP"]

        if cost is not None and (
            not np.isfinite(cost) or cost < 0
        ):
            raise AssertionError(
                f"{name}: invalid pumping cost."
            )

    field_total = sum(
        field["allocated_L"]
        for field in field_allocations.values()
    )

    if not np.isclose(
        total_allocated,
        field_total,
        atol=0.001,
    ):
        raise AssertionError(
            f"Reported total ({total_allocated} L) does not match "
            f"field total ({field_total} L)."
        )

    if total_allocated > budget + 0.001:
        raise AssertionError(
            f"Budget exceeded! Allocated {total_allocated} L, "
            f"but only {budget} L is available."
        )

    expected_deficit = max(
        total_required - total_allocated,
        0,
    )

    if not np.isclose(
        reported_deficit,
        expected_deficit,
        atol=0.011,
    ):
        raise AssertionError(
            f"Incorrect deficit: reported {reported_deficit} L, "
            f"expected approximately {expected_deficit} L."
        )

    costs = [
        field["cost_EGP"]
        for field in field_allocations.values()
    ]

    if any(cost is None for cost in costs):

        if report["total_cost_EGP"] is not None:
            raise AssertionError(
                "Total cost must be unavailable when field costs "
                "are unavailable."
            )

    else:

        expected_cost = round(sum(costs), 2)

        if not np.isclose(
            report["total_cost_EGP"],
            expected_cost,
            atol=0.01,
        ):
            raise AssertionError(
                "Reported total cost does not match field costs."
            )

    print(
        f"Validation PASSED: {report['method']} "
        f"| Budget: {budget:.2f} L "
        f"| Allocated: {total_allocated:.2f} L"
    )


# ============================================================
# PRINT REPORT
# ============================================================

def print_report(report):

    total_cost = report["total_cost_EGP"]

    cost_text = (
        f"{total_cost:,.2f} EGP"
        if total_cost is not None
        else "N/A (not configured)"
    )

    print(
        f"\nBudget: {report['scenario_budget_L']:,.2f} L"
        f"  |  Required: {report['total_required_L']:,.2f} L"
        f"  |  Allocated: {report['total_allocated_L']:,.2f} L"
        f"  |  Water deficit: {report['water_deficit_L']:,.2f} L"
        f" ({report['water_deficit_pct']}%)"
        f"  |  Pumping cost: {cost_text}\n"
    )

    print(
        f"  {'Field':<12} {'Crop':<9} {'Priority':<8}"
        f" {'Predicted':>10} {'Required':>10}"
        f" {'Allocated':>10} {'Fill%':>6}  {'Time':<6}"
        f" {'Cost (EGP)':>14}"
    )

    print("  " + "-" * 110)

    for name, data in report["fields"].items():

        cost = data["cost_EGP"]

        cost_text = (
            f"{cost:,.2f}"
            if cost is not None
            else "N/A"
        )

        print(
            f"  {name:<12}"
            f" {data['crop']:<9}"
            f" {data.get('priority', 'N/A'):<8}"
            f" {data['ir_mm_day']:>9.3f}"
            f" {data['required_L']:>9.2f}L"
            f" {data['allocated_L']:>9.2f}L"
            f" {data['fulfilment_pct']:>5.1f}%"
            f"  {data.get('irrigation_time', 'N/A'):<6}"
            f" {cost_text:>14}"
        )


# ============================================================
# SAVE REPORTS
# ============================================================

def save_reports(label, optimized_report, traditional_report, budget):

    field_comparison = {}

    for name in optimized_report["fields"]:

        opt = optimized_report["fields"][name]
        trad = traditional_report["fields"][name]

        field_comparison[name] = {
            "crop": opt["crop"],
            "traditional_allocated_L": trad["allocated_L"],
            "traditional_fulfilment_pct": trad["fulfilment_pct"],
            "optimized_allocated_L": opt["allocated_L"],
            "optimized_fulfilment_pct": opt["fulfilment_pct"],
        }

    comparison = {
        "scenario": label,
        "methodology": (
            "Traditional baseline distributes equal irrigation depth "
            "per unit area, capped at each field's predicted requirement. "
            "Weighted progressive filling uses demand-based weights: "
            "1 for Low, 2 for Medium, and 3 for High predicted "
            "irrigation demand."
        ),
        "budget_L": round(budget, 2),
        "traditional_uniform": traditional_report,
        "weighted_progressive_filling": optimized_report,
        "field_comparison": field_comparison,
    }

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    output_path = (
        REPORT_DIR / f"irrigation_plan_{label}.json"
    )

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            optimized_report,
            f,
            indent=4,
        )

    traditional_path = (
        REPORT_DIR / f"traditional_plan_{label}.json"
    )

    with open(traditional_path, "w", encoding="utf-8") as f:
        json.dump(
            traditional_report,
            f,
            indent=4,
        )

    comparison_path = (
        REPORT_DIR / f"allocation_comparison_{label}.json"
    )

    with open(comparison_path, "w", encoding="utf-8") as f:
        json.dump(
            comparison,
            f,
            indent=4,
        )

    print(f"\nWeighted allocation saved: {output_path}")
    print(f"Traditional allocation saved: {traditional_path}")
    print(f"Comparison saved: {comparison_path}")


# ============================================================
# MAIN
# ============================================================

def main():

    parser = argparse.ArgumentParser(
        description="AI-powered irrigation allocation"
    )

    parser.add_argument(
        "--input",
        type=str,
        default=str(DEFAULT_INPUT),
        help="Path to optimizer input CSV",
    )

    parser.add_argument(
        "--budget",
        type=float,
        default=None,
        help="Custom available water budget in litres",
    )

    args = parser.parse_args()

    input_path = Path(args.input)

    if not input_path.is_absolute():
        input_path = ROOT / input_path

    fields = load_fields(input_path)

    total_required = sum(
        field["ir_mm"] * field["area_m2"]
        for field in fields
    )

    scenarios = {
        "full": total_required,
        "normal": total_required * 0.80,
        "drought": total_required * 0.50,
        "severe_drought": 2000,
        "very_low": 100,
        "zero_supply": 0,
        "excess_supply": total_required * 1.25,
    }

    if args.budget is not None:
        scenarios = {
            "custom": args.budget
        }

    print("\n" + "=" * 60)
    print("IRRIGATION COST CONFIGURATION")
    print("=" * 60)

    print(f"Water source: {COST_CONFIG['source']}")

    if COST_CONFIG["source"] == "unknown":
        print("Pumping cost: Not configured")
        print(
            "Water allocation will continue normally, "
            "but monetary cost will be reported as N/A."
        )

    print("=" * 60)

    for label, budget in scenarios.items():

        print("\n" + "=" * 60)
        print(f"SCENARIO: {label.upper()}")
        print("=" * 60)

        optimized_report = allocate(
            fields,
            budget,
        )

        traditional_report = allocate_traditional(
            fields,
            budget,
        )

        print("\n--- Mathematical Validation ---")

        validate_allocation_report(optimized_report)
        validate_allocation_report(traditional_report)

        print("\n--- Weighted Progressive-Filling Allocation ---")
        print_report(optimized_report)

        print("\n--- Traditional Uniform-Depth Allocation ---")
        print_report(traditional_report)

        print("\n--- Traditional vs. Weighted Comparison ---")

        print(
            f"{'Field':<15}"
            f"{'Traditional':>16}"
            f"{'Weighted':>16}"
        )

        for name in optimized_report["fields"]:

            opt = optimized_report["fields"][name]
            trad = traditional_report["fields"][name]

            print(
                f"{name:<15}"
                f"{trad['fulfilment_pct']:>15.1f}%"
                f"{opt['fulfilment_pct']:>15.1f}%"
            )

        save_reports(
            label,
            optimized_report,
            traditional_report,
            budget,
        )


if __name__ == "__main__":
    main()

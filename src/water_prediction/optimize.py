import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORT_DIR = ROOT / "reports" / "results"

COST_PER_LITRE = 0.01

TIME_SLOTS = ["06:00", "06:30", "07:00", "07:30", "08:00",
              "08:30", "09:00", "09:30", "10:00", "10:30"]


def allocate(fields, available_litres):
    for f in fields:
        f["required_L"] = f["ir_mm"] * f["area_m2"]

    total_required = sum(f["required_L"] for f in fields)
    ranked = sorted(fields, key=lambda f: f["ir_mm"], reverse=True)

    budget_left = available_litres
    allocation = {}

    for rank, f in enumerate(ranked):
        required = f["required_L"]

        if budget_left <= 0:
            allocated = 0.0
        elif budget_left >= required:
            allocated = required
        else:
            remaining = sum(g["required_L"] for g in ranked[rank:])
            allocated = (required / remaining) * budget_left

        allocated = round(allocated, 2)
        budget_left = max(0.0, budget_left - allocated)

        fulfilment = round(min(allocated / required * 100, 100.0), 1) if required > 0 else 100.0

        if f["ir_mm"] >= 6:
            priority = "High"
        elif f["ir_mm"] >= 4:
            priority = "Medium"
        else:
            priority = "Low"

        allocation[f["name"]] = {
            "ir_mm_day": f["ir_mm"],
            "area_m2": f["area_m2"],
            "crop": f.get("crop", "unknown"),
            "required_L": round(required, 2),
            "allocated_L": allocated,
            "fulfilment_pct": fulfilment,
            "irrigation_time": TIME_SLOTS[min(rank, len(TIME_SLOTS) - 1)],
            "cost_EGP": round(allocated * COST_PER_LITRE, 2),
            "priority": priority,
        }

    total_allocated = sum(v["allocated_L"] for v in allocation.values())
    total_cost = sum(v["cost_EGP"] for v in allocation.values())
    water_saved = total_required - total_allocated

    return {
        "scenario_budget_L": available_litres,
        "total_required_L": round(total_required, 2),
        "total_allocated_L": round(total_allocated, 2),
        "water_saved_L": round(water_saved, 2),
        "water_saved_pct": round(water_saved / total_required * 100, 1) if total_required else 0,
        "total_cost_EGP": round(total_cost, 2),
        "fields": allocation,
    }


def print_report(report):
    print(f"\nBudget: {report['scenario_budget_L']:,.0f} L  |  "
          f"Required: {report['total_required_L']:,.0f} L  |  "
          f"Saved: {report['water_saved_L']:,.0f} L ({report['water_saved_pct']}%)  |  "
          f"Cost: {report['total_cost_EGP']:.2f} EGP\n")

    print(f"  {'Field':<12} {'Priority':<8} {'Required':>9} {'Allocated':>9} {'Fill%':>6}  {'Time':<6}  {'Cost':>7}")
    print("  " + "-" * 62)

    for name, d in report["fields"].items():
        print(f"  {name:<12} {d['priority']:<8} "
              f"{d['required_L']:>8.1f}L {d['allocated_L']:>8.1f}L "
              f"{d['fulfilment_pct']:>5.1f}%  {d['irrigation_time']:<6}  "
              f"{d['cost_EGP']:>6.2f} EGP")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", default="normal", choices=["full", "normal", "drought"])
    parser.add_argument("--budget", type=float, default=None)
    args = parser.parse_args()

    fields = [
        {"name": "Field_A", "ir_mm": 5.2, "area_m2": 1000, "crop": "wheat"},
        {"name": "Field_B", "ir_mm": 3.8, "area_m2": 500, "crop": "corn"},
        {"name": "Field_C", "ir_mm": 6.1, "area_m2": 800, "crop": "cotton"},
        {"name": "Field_D", "ir_mm": 4.5, "area_m2": 600, "crop": "rice"},
    ]

    total_required = sum(f["ir_mm"] * f["area_m2"] for f in fields)
    scenario_ratios = {"full": 1.0, "normal": 0.80, "drought": 0.50}

    if args.budget is not None:
        budget = args.budget
        label = f"custom_{int(budget)}L"
    else:
        budget = total_required * scenario_ratios[args.scenario]
        label = args.scenario

    print(f"\nScenario: {label}  —  Budget: {budget:,.0f} L")

    report = allocate(fields, budget)
    print_report(report)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = REPORT_DIR / f"irrigation_plan_{label}.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nReport saved to: {out_path}\n")


if __name__ == "__main__":
    main()

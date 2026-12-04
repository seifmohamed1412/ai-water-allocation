import pytest

from core.allocation import allocate, scenario_metrics, traditional

FIELDS = [
    {"name": "Field_A", "ir_mm": 5.2, "area_m2": 1000, "crop": "wheat"},
    {"name": "Field_B", "ir_mm": 3.8, "area_m2": 500, "crop": "maize"},
    {"name": "Field_C", "ir_mm": 6.1, "area_m2": 800, "crop": "cotton"},
    {"name": "Field_D", "ir_mm": 4.5, "area_m2": 600, "crop": "rice"},
]

REQUIRED = 14680


@pytest.mark.parametrize("share, expected", [
    (1.0, {
        "Field_C": 4880.00,
        "Field_A": 5200.00,
        "Field_D": 2700.00,
        "Field_B": 1900.00,
    }),
    (0.8, {
        "Field_C": 4620.59,
        "Field_A": 3850.49,
        "Field_D": 2310.30,
        "Field_B": 962.62,
    }),
    (0.5, {
        "Field_C": 2887.87,
        "Field_A": 2406.56,
        "Field_D": 1443.93,
        "Field_B": 601.64,
    }),
])
def test_matches_root_optimizer(share, expected):
    report = allocate(FIELDS, REQUIRED * share)

    for name, litres in expected.items():
        assert report["fields"][name]["allocated_L"] == pytest.approx(
            litres, abs=0.02
        )

    assert report["unmet_L"] == pytest.approx(
        REQUIRED * (1 - share), abs=0.1
    )


def test_inputs_are_not_modified():
    before = [dict(f) for f in FIELDS]

    allocate(FIELDS, 1000)
    traditional(FIELDS, 1000)

    assert FIELDS == before


@pytest.mark.parametrize("budget", [0, 1, 1500, 7340, REQUIRED, 10 * REQUIRED])
def test_limits(budget):
    for method in (allocate, traditional):
        report = method(FIELDS, budget)

        assert report["total_allocated_L"] <= min(budget, REQUIRED) + 0.05
        assert report["total_allocated_L"] == pytest.approx(
            min(budget, REQUIRED), abs=0.05
        )

        assert all(
            -0.01 <= r["allocated_L"] <= r["required_L"] + 0.01
            for r in report["fields"].values()
        )


def test_traditional_method_uses_equal_depth():
    report = traditional(FIELDS, REQUIRED * 0.8)

    expected = {
        "Field_A": 4101.67,
        "Field_B": 1900.00,
        "Field_C": 3281.33,
        "Field_D": 2461.00,
    }

    for name, litres in expected.items():
        assert report["fields"][name]["allocated_L"] == pytest.approx(
            litres, abs=0.02
        )

    metrics = scenario_metrics(report)

    assert metrics["high_met"] == pytest.approx(67.24036885, abs=0.01)
    assert metrics["worst_met"] == pytest.approx(67.2, abs=0.1)


def test_allocator_does_not_accept_unconfigured_pumping_cost():
    with pytest.raises(TypeError):
        allocate(FIELDS, 5000, 0.01)


def test_empty_and_zero_need():
    assert allocate([], 100)["total_allocated_L"] == 0

    dry = [
        {"name": "Field_A", "ir_mm": 0.0, "area_m2": 10, "crop": "wheat"}
    ]

    for method in (allocate, traditional):
        report = method(dry, 100)

        assert report["total_allocated_L"] == 0
        assert scenario_metrics(report)["worst_met"] is None

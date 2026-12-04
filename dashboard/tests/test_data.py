from core import data
from core.allocation import SCENARIOS, allocate, traditional


def test_every_location_and_date():
    keys = {(loc, date) for loc, date, _ in data._ROWS}
    for loc, date in keys:
        fields = [{"name": c, "crop": c, "area_m2": 500, "ir_mm": p["predicted_mm"]}
                  for c in data.CROPS if (p := data.prediction(loc, date, c))]
        need = sum(f["ir_mm"] * f["area_m2"] for f in fields)
        assert need >= 0
        for share in SCENARIOS.values():
            for method in (allocate, traditional):
                got = method(fields, need * share)["total_allocated_L"]
                assert abs(got - need * share) < 0.1


def test_weather():
    days = data.weather_before(1, "2024-06-15")
    assert len(days) == 7 and all(0 <= d["RH"] <= 100 for d in days)

"""Read the prepared files in data/ (built by tools/build_data.py)."""
import csv
import datetime as dt
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
SUMMARY = json.loads((DATA_DIR / "summary.json").read_text(encoding="utf-8"))
LOCATIONS = {loc["id"]: loc for loc in SUMMARY["locations"]}
DATE_MIN, DATE_MAX = SUMMARY["date_min"], SUMMARY["date_max"]
CROPS = ["wheat", "maize", "cotton", "rice", "tomato", "potato"]
WEATHER = ["Tmean", "RH", "Rs", "wind_2m", "rain_mm", "ET0_mm"]

_ROWS = {}
with open(DATA_DIR / "predictions.csv", newline="", encoding="utf-8") as handle:
    for row in csv.DictReader(handle):
        _ROWS[int(row["loc"]), row["date"], row["crop"]] = row


def prediction(loc, date, crop):
    """Model output for one location, date and crop, or None when the crop is out of season."""
    row = _ROWS.get((loc, date, crop))
    if row is None:
        return None
    return {
        "predicted_mm": float(row["predicted_mm"]),
        "reference_mm": float(row["reference_mm"]),
        "stage": row["stage"],
        "dap": int(row["dap"]),
        "kc": float(row["kc"]),
        "effects": [(label, float(row[f"effect_{i}"])) for i, label in enumerate(SUMMARY["groups"])],
    }


def _windows():
    seasons = {}
    for crop in CROPS:
        days = sorted({date for _, date, c in _ROWS if c == crop})
        runs = [[days[0], days[0]]]
        for day in days[1:]:
            gap = dt.date.fromisoformat(day) - dt.date.fromisoformat(runs[-1][1])
            if gap.days == 1:
                runs[-1][1] = day
            else:
                runs.append([day, day])
        seasons[crop] = runs
    return seasons


_SEASONS = _windows()


def season_window(crop):
    """Date ranges that have data for a crop, as text."""
    fmt = lambda d: f"{dt.date.fromisoformat(d):%d %b %Y}"
    return ", ".join(f"{fmt(a)} to {fmt(b)}" for a, b in _SEASONS[crop])


_DAILY = {}
with open(DATA_DIR / "nasa_daily.csv", newline="", encoding="utf-8") as handle:
    for row in csv.DictReader(handle):
        _DAILY[int(row["loc"]), dt.date.fromisoformat(row["date"])] = {name: float(row[name]) for name in WEATHER}


def daily_weather(loc, date, days=7):
    """{day: weather} for the days before `date` that the team's NASA POWER file has, for any crop."""
    end = dt.date.fromisoformat(date)
    days_back = (end - dt.timedelta(days=k) for k in range(days, 0, -1))
    return {d: _DAILY[loc, d] for d in days_back if (loc, d) in _DAILY}


def weather_before(loc, date, days=7):
    """Observed weather of the days before `date`.

    A row dated D stores the weather of D-1. Where crops disagree slightly about
    the same day, the value furthest from the middle of the group is shown.
    """
    end = dt.date.fromisoformat(date)
    out = []
    for back in range(days, 0, -1):
        day = end - dt.timedelta(days=back)
        key = (day + dt.timedelta(days=1)).isoformat()
        rows = [r for c in CROPS if (r := _ROWS.get((loc, key, c)))]
        entry = {"date": day}
        for name in WEATHER:
            values = sorted(float(r[f"{name}_prev"]) for r in rows)
            if values:
                middle = values[len(values) // 2]
                entry[name] = max(values, key=lambda v: abs(v - middle))
            else:
                entry[name] = None
        out.append(entry)
    return out


"""Build provisional model inputs from historical daily weather.

The original training feature-engineering pipeline is unavailable.
This implementation preserves the dashboard's existing feature logic
but rejects incomplete weather windows rather than silently using
partial rolling averages.
"""

import datetime as dt
import math

from .model import META

WEATHER = ["Tmean", "RH", "Rs", "wind_2m", "rain_mm", "ET0_mm"]


def days_after_planting(crop, date):
    """Return days since planting, or None when the crop is out of season."""
    info = META["crops"][crop]
    month, day = info["planting"]

    planted = dt.date(date.year, month, day)

    if planted > date:
        planted = dt.date(date.year - 1, month, day)

    dap = (date - planted).days

    return dap if 1 <= dap <= len(info["kc"]) else None


def season_text(crop):
    info = META["crops"][crop]
    planted = dt.date(2025, *info["planting"])

    first = planted + dt.timedelta(days=1)
    last = planted + dt.timedelta(days=len(info["kc"]))

    return f"{first.day} {first:%b} to {last.day} {last:%b}"


def build(crop, date, loc, weather, assume=False):
    """Build model inputs and crop information.

    Returns:
        (feature_row, info), or None if the crop is out of season
        or the required weather observations are incomplete.

    Weather must be a dictionary:
        {datetime.date: {weather_variable: value}}

    For each weather variable, the builder requires all available
    days within the expected history window. No partial rolling
    averages are accepted.
    """

    dap = days_after_planting(crop, date)
    assumed = dap is None

    if assumed:
        if not assume:
            return None

        dap = len(META["crops"][crop]["kc"]) // 2

    info = META["crops"][crop]
    place = META["locations"][str(loc)]

    kc = info["kc"][dap - 1]
    stage = info["stage"][dap - 1]

    raw = {
        "Kc": kc,
        "days_after_planting": dap,
        **place,
    }

    # The required history is limited to the first seven days
    # or the number of days since planting, whichever is smaller.
    required_days = min(dap, 7)

    dates = [
        date - dt.timedelta(days=k)
        for k in range(1, required_days + 1)
    ]

    # Reject the entire prediction if any required date is absent.
    if any(day not in weather for day in dates):
        return None

    # Build weather features only when all required values are valid.
    for name in WEATHER:
        try:
            previous = [
                float(weather[day][name])
                for day in dates
            ]
        except (KeyError, TypeError, ValueError):
            return None

        if not all(math.isfinite(value) for value in previous):
            return None

        raw[f"{name}_lag1"] = previous[0]

        for n in (3, 7):
            used = previous[:n]
            raw[f"{name}_roll{n}"] = sum(used) / len(used)

    # Preserve the existing numerical scaling.
    values = {
        name: (raw[name] - mean) / scale
        for name, mean, scale in zip(
            META["scale_cols"],
            META["mean"],
            META["scale"],
        )
    }

    # Preserve the existing seasonal features.
    for name, turn in (
        ("doy", date.timetuple().tm_yday / 365.25),
        ("month", date.month / 12),
    ):
        values[f"{name}_sin"] = math.sin(2 * math.pi * turn)
        values[f"{name}_cos"] = math.cos(2 * math.pi * turn)

    values["has_outlier"] = 0.0

    values[f"crop_{crop}"] = 1.0
    values[f"stage_{stage}"] = 1.0

    row = [
        values.get(name, 0.0)
        for name in META["features"]
    ]

    return row, {
        "stage": stage,
        "dap": dap,
        "kc": kc,
        "assumed": assumed,
    }

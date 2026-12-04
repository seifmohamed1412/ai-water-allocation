"""Water requirement for a day that is not in the prepared test data, from recent weather."""
from . import features
from .user_model import explain

def prediction(loc, date, crop, weather):
    """Same fields as core.data.prediction(), plus "assumed" for a crop outside its usual season.

    None only when there is no weather before the date."""
    built = features.build(crop, date, loc, weather, assume=True)
    if built is None:
        return None
    row, info = built
    value, effects = explain(row, crop)
    return {"predicted_mm": value, "reference_mm": None, "effects": effects, **info}

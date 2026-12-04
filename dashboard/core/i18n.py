"""English / Arabic text for the dashboard.

English is the source language: every text in the templates and in app.py is the English sentence itself,
and ARABIC (core/i18n_ar.py) maps it to the Arabic one. A text with no entry is shown in English.
The chosen language travels in the address (?lang=ar), like all other choices.
"""
import datetime as dt
import re

from flask import has_request_context, request
from markupsafe import Markup, escape

from .i18n_ar import ARABIC, CROPS, GOVERNORATES, LOCATIONS, MONTHS, STAGES

DEFAULT = "en"
LANGUAGES = (("en", "English"), ("ar", "العربية"))
CODES = tuple(code for code, _ in LANGUAGES)
_MONTH_ABBR = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def current():
    """Language of the running request (English outside a request)."""
    if has_request_context():
        code = request.args.get("lang")
        if code in CODES:
            return code
    return DEFAULT


def _isolate(values):
    """Keep a date such as 2024-10-11 in its own left-to-right run inside Arabic text."""
    if current() != "ar":
        return values
    return {k: f"\u2066{v}\u2069" if isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v) else v
            for k, v in values.items()}


def text(source, **values):
    """The source text in the current language, with {name} placeholders filled in."""
    out = ARABIC.get(source, source) if current() == "ar" else source
    return out.format(**_isolate(values)) if values else out


def markup(source, **values):
    """Text for a template. A sentence that contains HTML written by us is passed through as it is; plain
    text is escaped. Placeholder values are always escaped."""
    out = ARABIC.get(source, source) if current() == "ar" else source
    out = Markup(out) if "<" in source else escape(out)
    return out.format(**_isolate(values)) if values else out


def fdate(day, pad=False):
    """12 Mar 2026 / 12 مارس 2026."""
    number = f"{day.day:02d}" if pad else str(day.day)
    month = MONTHS[day.month - 1] if current() == "ar" else _MONTH_ABBR[day.month - 1]
    return f"{number} {month} {day.year}"


def localize_dates(value):
    """Translate the month names and the word 'to' inside a ready-made English date range."""
    if current() != "ar":
        return value
    value = re.sub(r"\b(" + "|".join(_MONTH_ABBR) + r")\b", lambda m: MONTHS[_MONTH_ABBR.index(m.group(1))], value)
    return value.replace(" to ", " " + ARABIC[" to "] + " ")


def _crop(value):
    return CROPS[value] if current() == "ar" and value in CROPS else str(value).capitalize()


def _stage(value):
    return STAGES[value] if current() == "ar" and value in STAGES else f"{str(value).capitalize()} stage"


def _field(name):
    return text("Field {key}", key=str(name)[-1])


def _location(place):
    return LOCATIONS.get(place["name"], place["name"]) if current() == "ar" else place["name"]


def _governorate(place):
    return GOVERNORATES.get(place["governorate"], place["governorate"]) if current() == "ar" else place["governorate"]


def _date(value, pad=False):
    return fdate(value, pad)


def init_app(app):
    """Make the translation helpers available in every template."""
    app.jinja_env.globals.update(_=markup, languages=LANGUAGES)
    app.jinja_env.filters.update(crop_name=_crop, stage_name=_stage, fname=_field, loc_name=_location,
                                 gov_name=_governorate, dfmt=_date)

    @app.context_processor
    def language():
        code = current()
        return {"lang": code, "dir": "rtl" if code == "ar" else "ltr"}

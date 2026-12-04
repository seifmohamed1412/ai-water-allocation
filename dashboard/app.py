"""AI Water Allocation dashboard (Flask).  Run: python app.py"""
import csv
import datetime as dt
import io
import json
import math
import zoneinfo
from pathlib import Path
from urllib.parse import urlencode

from flask import Flask, Response, redirect, render_template, request, send_from_directory

from core import i18n
from core.i18n import text as t


def allocate(active, available):
    """Load the irrigation allocator only when allocation is requested."""
    from core.allocation import allocate as run_allocation
    return run_allocation(active, available)

ROOT = Path(__file__).resolve().parent
VISION_METRICS_PATH = ROOT.parent / "reports" / "computer_vision" / "test_metrics.json"


def _vision_evaluation_metrics():
    """Load and validate metrics from the held-out YOLO test evaluation."""
    if not VISION_METRICS_PATH.is_file():
        return None

    report = json.loads(VISION_METRICS_PATH.read_text(encoding="utf-8"))

    if not isinstance(report, dict) or report.get("split") != "test":
        raise ValueError("Vision evaluation report must contain held-out test metrics.")

    if not isinstance(report.get("model"), str):
        raise ValueError("Vision evaluation report is missing its model name.")

    if not isinstance(report.get("classes"), list):
        raise ValueError("Vision evaluation report is missing its class names.")

    required_metrics = ("precision", "recall", "mAP50", "mAP50_95")
    for group in ("box", "mask"):
        values = report.get(group)
        if not isinstance(values, dict):
            raise ValueError(f"Vision evaluation report is missing {group} metrics.")

        for key in required_metrics:
            value = values.get(key)
            if not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 1:
                raise ValueError(f"Invalid {group} metric: {key}")

    return report


app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 4 * 1024 * 1024
i18n.init_app(app)

PAGES = [
    ("overview", "/", "Overview", "dashboard"),
    ("fields", "/fields", "Fields & inputs", "agriculture"),
    ("allocation", "/allocation", "Water allocation", "waves"),
    ("compare", "/compare", "Compare scenarios", "compare_arrows"),
    ("economics", "/economics", "Economics", "monetization_on"),
    ("image", "/image-analysis", "Image analysis", "satellite_alt"),
    ("evaluation", "/model-evaluation", "Model evaluation", "analytics"),
    ("about", "/about", "About", "info"),
]
SCENARIO_LABELS = {"full": "Full (100%)", "normal": "Normal (80%)", "drought": "Drought (50%)", "custom": "Custom"}
try:
    EGYPT = zoneinfo.ZoneInfo("Africa/Cairo")
except zoneinfo.ZoneInfoNotFoundError:  # no time zone database installed
    EGYPT = dt.timezone(dt.timedelta(hours=2))


def today():
    return dt.datetime.now(EGYPT).date()


FIELD_KEYS = ("A", "B", "C", "D")
INPUT_KEYS = ("loc", "date", *(f"{k.lower()}_{part}" for k in FIELD_KEYS for part in ("crop", "area")))
MAX_AREA, MAX_BUDGET = 10_000_000, 1_000_000_000


def _number(args, key, default, low, high, label, errors, note=True):
    raw = args.get(key, "").strip()
    if not raw:
        return default
    try:
        value = float(raw)
    except ValueError:
        value = math.nan
    if not (math.isfinite(value) and low <= value <= high):
        errors.append(t("{label} must be a number between {low:,g} and {high:,g}.", label=label, low=low, high=high)
                      + (" " + t("The default was used.") if note else ""))
        return default
    return value


def read_state(args):
    """All user choices live in the URL, so the app needs no database or session.

    Location, date and fields have no defaults: they stay empty until the user enters them.
    """
    from core import data
    errors = []
    submitted = any(key in args for key in INPUT_KEYS)

    raw = args.get("loc", "").strip()
    loc = args.get("loc", type=int)
    if loc not in data.LOCATIONS:
        loc = None
        if raw:
            errors.append(t("Unknown location. Choose one from the list."))
        elif submitted:
            errors.append(t("Choose a location."))

    # A date in the address means a past date unless mode=today is given.
    mode = args.get("mode") if args.get("mode") in ("today", "history") else ("history" if "date" in args else "today")
    raw = args.get("date", "").strip()
    date = None
    if mode == "today":
        date = today().isoformat()
    elif raw:
        try:
            date = dt.date.fromisoformat(raw).isoformat()
            if not data.DATE_MIN <= date <= data.DATE_MAX:
                raise ValueError
        except ValueError:
            errors.append(t("Date must be between {start} and {end}.", start=data.DATE_MIN, end=data.DATE_MAX))
            date = None
    elif submitted:
        errors.append(t("Choose a date."))

    fields, touched = [], False
    for key in FIELD_KEYS:
        raw_crop = args.get(f"{key.lower()}_crop", "").strip()
        raw_area = args.get(f"{key.lower()}_area", "").strip()
        touched = touched or bool(raw_crop or raw_area)
        crop = raw_crop if raw_crop in data.CROPS else None
        if raw_crop and not crop:
            errors.append(t("Field {key}: unsupported crop. Choose one from the list.", key=key))
        area = _number(args, f"{key.lower()}_area", None, 1, MAX_AREA, t("Field {key} area (m²)", key=key), errors, note=False)
        if raw_area and not raw_crop:
            errors.append(t("Field {key}: choose a crop.", key=key))
        if raw_crop and not raw_area:
            errors.append(t("Field {key}: enter the area.", key=key))
        fields.append({"key": key, "name": f"Field {key}", "crop": crop, "area_m2": area})
    if submitted and not touched:
        errors.append(t("Enter the crop and area of at least one field."))

    scenario = args.get("scenario", "normal")
    if scenario not in SCENARIO_LABELS:
        scenario = "normal"
    budget = _number(args, "budget", None, 0, MAX_BUDGET, t("Available water (litres)"), errors)
    ready = bool(loc and date and any(f["crop"] and f["area_m2"] for f in fields))
    return {"resolved": False, "mode": mode, "loc": loc, "date": date, "scenario": scenario, "fields": fields,
            "budget": budget, "errors": errors, "ready": ready}


def predict_fields(state):
    """Build field-level water predictions without running the allocator."""
    from core import data, live, weather
    active = []
    unavailable = []
    entered = state["fields"] if state["ready"] else []
    recent = None

    if entered and state["mode"] == "today":
        try:
            recent = weather.recent(
                state["loc"],
                dt.date.fromisoformat(state["date"]),
            )
            state["date"] = (max(recent) + dt.timedelta(days=1)).isoformat()
            state["resolved"] = True
        except weather.WeatherError as error:
            state["errors"].append(
                t(
                    "Live weather is not available: {error} Try again in a minute, or use a past date.",
                    error=t(str(error)),
                )
            )
            state["ready"], entered = False, []

    for field in entered:
        if not (field["crop"] and field["area_m2"]):
            continue

        day = dt.date.fromisoformat(state["date"])

        if state["mode"] == "today":
            prediction = live.prediction(
                state["loc"], day, field["crop"], recent
            )
        else:
            historical_weather = data.daily_weather(
                state["loc"], state["date"]
            )
            prediction = live.prediction(
                state["loc"], day, field["crop"], historical_weather
            )

        if prediction is None:
            unavailable.append({
                **field,
                "reason": (
                    "Insufficient complete weather history for "
                    "the model's required feature window."
                ),
            })
            continue

        active.append({
            "assumed": False,
            **field,
            **prediction,
            "ir_mm": prediction["predicted_mm"],
        })

    required = sum(
        field["ir_mm"] * field["area_m2"]
        for field in active
    )

    return {
        "active": active,
        "unavailable": unavailable,
        "assumed": [field for field in active if field["assumed"]],
        "required": required,
        "info": {field["name"]: field for field in active},
    }


def add_budgets(result, state):
    """Add available-water scenarios without creating an allocation plan."""
    from core.allocation import SCENARIOS
    required = result["required"]

    budgets = {
        key: required * ratio
        for key, ratio in SCENARIOS.items()
    }
    budgets["custom"] = (
        state["budget"]
        if state["budget"] is not None
        else budgets["normal"]
    )

    return {
        **result,
        "budgets": budgets,
        "available": budgets[state["scenario"]],
    }


def compute(state):
    """Full prediction and allocation workflow for pages that need a plan."""
    result = add_budgets(predict_fields(state), state)
    return {
        **result,
        "plan": allocate(result["active"], result["available"]),
    }


def link_args(state):
    """Query parameters that carry the user's choices from page to page."""
    q = {}
    if i18n.current() != i18n.DEFAULT:
        q["lang"] = i18n.current()
    if state["loc"] is not None:
        q["loc"] = state["loc"]
    if state["mode"] == "history":
        q["mode"] = "history"
        if state["date"] is not None:
            q["date"] = state["date"]
    if state["scenario"] != "normal":
        q["scenario"] = state["scenario"]
    if state["budget"] is not None:
        q["budget"] = f"{state['budget']:.12g}"
    for f in state["fields"]:
        key = f["key"].lower()
        if f["crop"] is not None:
            q[f"{key}_crop"] = f["crop"]
        if f["area_m2"] is not None:
            q[f"{key}_area"] = f"{f['area_m2']:.12g}"
    return q


def page(name, template, *, result=None, state=None, with_prediction=True,
         with_allocation=False, **extra):
    # Independent pages must not initialize or read irrigation state/data.
    if name == "image" or (name == "evaluation" and extra.get("tab") == "image"):
        def url(path, **changes):
            query = {}
            if i18n.current() != i18n.DEFAULT:
                query["lang"] = i18n.current()
            query.update(changes)
            query = {k: v for k, v in query.items() if v is not None}
            return path + ("?" + urlencode(query) if query else "")

        def lang_url(code):
            changes = {"lang": None if code == i18n.DEFAULT else code}
            if name == "evaluation" and "tab" in request.args:
                changes["tab"] = request.args["tab"]
            return url(request.path, **changes)

        return render_template(
            template, page=name, pages=PAGES, lang_url=lang_url, url=url,
            location=None, date_label=None, **extra,
        )

    from core import data
    from core.allocation import HIGH_MM, MEDIUM_MM

    if state is None:
        state = read_state(request.args)

    if result is None:
        if with_allocation:
            result = compute(state)
        elif with_prediction:
            result = add_budgets(predict_fields(state), state)
        else:
            result = {
                "active": [],
                "unavailable": [],
                "assumed": [],
                "required": 0.0,
                "budgets": {},
                "available": 0.0,
                "info": {},
            }

    plan = result.get("plan", {"fields": {}})
    query = link_args(state)

    def url(path, **changes):
        q = {**query, **changes}
        q = {k: v for k, v in q.items() if v is not None}
        return path + ("?" + urlencode(q) if q else "")

    def lang_url(code):
        extra = {"tab": request.args["tab"]} if name == "evaluation" and "tab" in request.args else {}
        return url(request.path, lang=None if code == i18n.DEFAULT else code, **extra)

    when = dt.date.fromisoformat(state["date"]) if state["date"] else None
    scenario_labels = {k: t(v) for k, v in SCENARIO_LABELS.items()}
    if when and state["mode"] == "today":
        date_label = t("Latest data, {date}", date=i18n.fdate(when)) if state["resolved"] else t("Latest available day")
    else:
        date_label = i18n.fdate(when) if when else None
    return render_template(
        template, page=name, pages=PAGES, lang_url=lang_url, state=state, query=query, url=url, r=result, plan=plan,
        location=data.LOCATIONS.get(state["loc"]), locations=data.LOCATIONS.values(), crops=data.CROPS,
        date_label=date_label, date_min=data.DATE_MIN, date_max=data.DATE_MAX,
        scenario_label=scenario_labels[state["scenario"]], scenario_labels=scenario_labels,
        summary=data.SUMMARY, high_mm=HIGH_MM, medium_mm=MEDIUM_MM, **extra,
    )


@app.template_filter("num")
def num(value, digits=0):
    return "—" if value is None else f"{value:,.{digits}f}"


@app.get("/static/<path:name>")
def static_files(name):
    return send_from_directory(ROOT / "public" / "static", name)


@app.get("/")
def overview():
    state = read_state(request.args)
    result = compute(state)
    rows = result["plan"]["fields"].values()
    top = max((r["required_L"] for r in rows), default=0)
    step = nice_step(top / 4) if top else 1
    return page(
        "overview", "overview.html", result=result, state=state,
        chart_step=step, chart_max=step * 4,
    )


def nice_step(x):
    base = 10 ** math.floor(math.log10(x))
    return next(m * base for m in (1, 2, 2.5, 5, 10) if m * base >= x)


@app.get("/fields")
def fields():
    from core import data, weather
    state = read_state(request.args)
    rows, note = [], None
    if state["loc"] is not None and state["date"] is not None:
        if state["mode"] == "today":
            try:
                recent = weather.recent(state["loc"], dt.date.fromisoformat(state["date"]))
                rows = [{"date": day, **values} for day, values in recent.items()]
                note = t("Latest complete day published by NASA POWER: {date}. The requirement is predicted for the day after.", date=i18n.fdate(max(recent), pad=True))
            except weather.WeatherError as error:
                note = t("Live weather is not available: {error}", error=t(str(error)))
        else:
            rows = data.weather_before(state["loc"], state["date"])
    return page("fields", "fields.html", weather=rows, weather_note=note)


def to_inputs(state):
    """Nothing to export yet: send the user to the input form."""
    query = urlencode(link_args(state))
    return redirect("/fields" + ("?" + query if query else ""))


@app.get("/allocation")
def allocation():
    return page("allocation", "allocation.html", with_allocation=True)


@app.get("/plan.csv")
def plan_csv():
    from core import data
    state = read_state(request.args)
    if not state["ready"]:
        return to_inputs(state)
    result = compute(state)
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["field", "location", "date", "scenario", "crop", "area_m2", "predicted_mm_day", "required_L",
                "allocated_L", "fulfilment_pct", "priority", "start_time", "water_cost_EGP"])
    for name, r in sorted(result["plan"]["fields"].items()):
        w.writerow([name, data.LOCATIONS[state["loc"]]["name"], state["date"], state["scenario"], r["crop"],
                    round(r["area_m2"], 2), round(r["ir_mm_day"], 3), round(r["required_L"], 2),
                    round(r["allocated_L"], 2), round(r["fulfilment_pct"], 1), r["priority"],
                    r["irrigation_time"] or "",
                    "" if r["cost_EGP"] is None else round(r["cost_EGP"], 2)])
    return Response(out.getvalue(), mimetype="text/csv", headers={
        "Content-Disposition": f"attachment; filename=irrigation_plan_{state['date']}_{state['scenario']}.csv"})


def comparison_rows(result):
    from core.allocation import allocate, scenario_metrics, traditional
    rows = []
    for key in ("full", "normal", "drought"):
        budget = result["budgets"][key]
        entry = {
            "key": key,
            "label": t(SCENARIO_LABELS[key]),
            "budget": budget,
        }

        for method, function in (
            ("optimized", allocate),
            ("traditional", traditional),
        ):
            report = function(result["active"], budget)
            entry[method] = {
                **scenario_metrics(report),
                "cost": report["total_cost_EGP"],
                "allocated": report["total_allocated_L"],
                "report": report,
            }

        rows.append(entry)

    return rows


@app.get("/compare")
def compare():
    state = read_state(request.args)
    result = add_budgets(predict_fields(state), state)
    return page(
        "compare", "compare.html",
        result=result, rows=comparison_rows(result),
    )


@app.get("/compare.csv")
def compare_csv():
    from core import data
    state = read_state(request.args)
    if not state["ready"]:
        return to_inputs(state)
    result = add_budgets(predict_fields(state), state)
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["location", "date", "scenario", "method", "available_L", "allocated_L", "water_deficit_L",
                "high_priority_met_pct", "worst_field_met_pct", "pumping_cost_EGP"])
    pct = lambda v: "" if v is None else round(v, 1)
    for row in comparison_rows(result):
        for method, label in (("optimized", "priority_based"), ("traditional", "uniform_split")):
            m = row[method]
            w.writerow([data.LOCATIONS[state["loc"]]["name"], state["date"], row["key"], label,
                        round(row["budget"], 2), round(m["allocated"], 2), round(m["water_deficit_L"], 2),
                        pct(m["high_met"]), pct(m["worst_met"]),
                        "" if m["cost"] is None else round(m["cost"], 2)])
    return Response(out.getvalue(), mimetype="text/csv", headers={
        "Content-Disposition": f"attachment; filename=comparison_{state['date']}.csv"})


@app.get("/economics")
def economics():
    from core.allocation import traditional
    state = read_state(request.args)
    result = compute(state)
    base = traditional(result["active"], result["available"])
    return page("economics", "economics.html", result=result, base=base)


@app.route("/image-analysis", methods=["GET", "POST"])
def image_analysis():
    found = image = error = None
    if request.method == "POST":
        upload = request.files.get("photo")
        if not upload or not upload.filename:
            error = t("Choose an image first.")
        else:
            try:
                from core.vision import analyse
                found, image, _ = analyse(upload.stream)
            except (OSError, ValueError, SyntaxError) as exc:
                app.logger.warning("image rejected: %s", exc)
                error = t("This file could not be read as an image. Use a JPG, PNG or WEBP photo.")
    return page(
        "image", "image.html", with_prediction=False,
        found=found, image=image, error=error,
    )


@app.errorhandler(413)
def too_large(_):
    return page(
        "image", "image.html", with_prediction=False,
        found=None, image=None,
        error=t("The image is larger than 4 MB. Choose a smaller one."),
    ), 413


@app.get("/model-evaluation")
def evaluation():
    tab = request.args.get("tab", "water")
    tab = tab if tab in ("water", "image") else "water"

    if tab == "water":
        from core.user_model import evaluation_metrics
        evaluation_data = {"water": evaluation_metrics()}
    else:
        evaluation_data = {"vision": _vision_evaluation_metrics()}

    return page(
        "evaluation",
        "evaluation.html",
        tab=tab,
        evaluation_data=evaluation_data,
        with_prediction=False,
    )


@app.get("/about")
def about():
    return page("about", "about.html", with_prediction=False)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)

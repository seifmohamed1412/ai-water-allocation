"""Latest-day mode: NASA POWER is replaced by a fake service, so no network is needed."""
import datetime as dt

import pytest

import app as app_module
from core import data, et0, features, live, weather
from core.model import META

TODAY = dt.date(2026, 12, 2)
LAST_PUBLISHED = dt.date(2026, 11, 28)  # NASA is a few days behind


def payload(params, last=LAST_PUBLISHED, hole=None):
    """A NASA POWER style answer for the asked period; days after `last` are filled with -999."""
    start = dt.datetime.strptime(params["start"], "%Y%m%d").date()
    end = dt.datetime.strptime(params["end"], "%Y%m%d").date()
    days = [start + dt.timedelta(days=i) for i in range((end - start).days + 1)]
    values = {"T2M": 17.0, "T2M_MAX": 23.0, "T2M_MIN": 11.0, "RH2M": 60.0, "WS2M": 2.3,
              "ALLSKY_SFC_SW_DWN": 14.0, "PRECTOTCORR": 0.0}
    series = {name: {d.strftime("%Y%m%d"): (v if d <= last else -999.0) for d in days} for name, v in values.items()}
    if hole is not None:
        series["RH2M"][hole.strftime("%Y%m%d")] = -999.0
    return {"properties": {"parameter": series}}


@pytest.fixture
def client():
    return app_module.app.test_client()


@pytest.fixture(autouse=True)
def fresh(monkeypatch):
    weather._cache.clear()
    monkeypatch.setattr(app_module, "today", lambda: TODAY)
    monkeypatch.setattr(weather, "_get", lambda url, params, timeout=30: payload(params))


def test_summer_reference_evaporation_is_plausible():
    value = et0.et0(29, 36, 22, 45, 3.0, 27, 10, 30.79, 180)
    assert 5.5 < value < 9.0
    assert et0.et0(5, 8, 2, 100, 0.5, 2, 10, 30.79, 355) < 1.0


def test_latest_complete_week_is_used():
    got = weather.recent(1, TODAY)
    assert max(got) == LAST_PUBLISHED and len(got) == 7
    assert min(got) == LAST_PUBLISHED - dt.timedelta(days=6)


def test_week_with_a_hole_moves_back(monkeypatch):
    hole = LAST_PUBLISHED - dt.timedelta(days=2)
    monkeypatch.setattr(weather, "_get", lambda url, params, timeout=30: payload(params, hole=hole))
    got = weather.recent(1, TODAY)
    assert max(got) == hole - dt.timedelta(days=1)


def test_no_complete_week_is_an_error(monkeypatch):
    monkeypatch.setattr(weather, "_get", lambda url, params, timeout=30: payload(params, last=dt.date(2020, 1, 1)))
    with pytest.raises(weather.WeatherError):
        weather.recent(1, TODAY)


def test_bad_answer_is_an_error(monkeypatch):
    monkeypatch.setattr(weather, "_get", lambda url, params, timeout=30: {"error": True})
    with pytest.raises(weather.WeatherError):
        weather.recent(1, TODAY)


def test_seasons_follow_the_calendar():
    assert features.days_after_planting("wheat", dt.date(2026, 12, 2)) == 17
    assert features.days_after_planting("wheat", dt.date(2027, 3, 14)) == 119
    assert features.days_after_planting("wheat", dt.date(2027, 3, 15)) is None
    assert features.days_after_planting("maize", dt.date(2026, 12, 2)) is None
    assert features.days_after_planting("wheat", dt.date(2026, 11, 15)) is None
    assert features.days_after_planting("wheat", dt.date(2026, 11, 16)) == 1


def test_inputs_have_every_model_feature():
    got = weather.recent(1, TODAY)
    row, info = features.build("wheat", LAST_PUBLISHED + dt.timedelta(days=1), 1, got)
    assert len(row) == len(META["features"]) and info["dap"] == 14


@pytest.mark.parametrize("crop, date", [("maize", "2024-06-15"), ("rice", "2023-07-20"), ("wheat", "2024-01-10")])
def test_live_path_matches_prepared_predictions(crop, date):
    """Rebuilding a prepared test day from its own weather gives the stored prediction."""
    day = dt.date.fromisoformat(date)
    past = {d["date"]: d for d in data.weather_before(1, date)}
    stored = data.prediction(1, date, crop)
    got = live.prediction(1, day, crop, past)
    assert got["stage"] == stored["stage"] and got["dap"] == stored["dap"]
    assert got["predicted_mm"] == pytest.approx(stored["predicted_mm"], abs=0.08)


def test_latest_day_page_uses_live_weather(client):
    html = client.get("/fields?loc=1&c_crop=wheat&c_area=500").get_data(as_text=True)
    assert 'role="alert"' not in html and "Latest data, 29 Nov 2026" in html and "NASA POWER, live" in html
    assert "14 days after planting" in html and "28 Nov 2026" in html
    overview = client.get("/?loc=1&c_crop=wheat&c_area=500").get_data(as_text=True)
    assert "No data entered yet" not in overview and "Latest data, 29 Nov 2026" in overview


def test_crop_out_of_season_is_calculated_and_flagged(client):
    html = client.get("/?loc=1&a_crop=maize&a_area=500&c_crop=wheat&c_area=100").get_data(as_text=True)
    assert "is outside its usual season" in html and "mid-season stage" in html
    assert "<strong>Field A (Maize)</strong> is outside" in html and "Field C (Wheat)</strong> is outside" not in html
    assert "Fields: <strong class=\"text-on-primary font-semibold\">2</strong>" in html  # both fields are counted


def test_weather_failure_is_reported(client, monkeypatch):
    def fail(url, params, timeout=30):
        raise weather.WeatherError("the weather service did not answer.")
    monkeypatch.setattr(weather, "_get", fail)
    html = client.get("/allocation?loc=1&c_crop=wheat&c_area=500").get_data(as_text=True)
    assert "Live weather is not available" in html and "No data entered yet" in html


def test_first_visit_is_still_empty(client):
    html = client.get("/").get_data(as_text=True)
    assert "Enter your data" in html and "Not selected" in html


def test_past_date_choice_is_carried(client):
    html = client.get("/economics?loc=1&mode=history&date=2024-06-15&b_crop=maize&b_area=100").get_data(as_text=True)
    assert "mode=history&amp;date=2024-06-15" in html
    html = client.get("/economics?loc=1&mode=today&date=2024-06-15&c_crop=wheat&c_area=100").get_data(as_text=True)
    assert "2024-06-15" not in html


def test_plan_csv_works_in_latest_day_mode(client):
    text = client.get("/plan.csv?loc=1&c_crop=wheat&c_area=500&scenario=normal").get_data(as_text=True)
    assert text.splitlines()[1].startswith("Field C")

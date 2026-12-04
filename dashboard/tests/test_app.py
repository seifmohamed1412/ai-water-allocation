import csv
import io
import json
from pathlib import Path

import pytest
from PIL import Image

import app as app_module
from app import app
from core import data

PAGES = ["/", "/fields", "/allocation", "/compare", "/economics", "/image-analysis",
         "/model-evaluation", "/model-evaluation?tab=image", "/about"]
SUMMER = ("a_crop=tomato&a_area=1000&b_crop=maize&b_area=500"
          "&c_crop=cotton&c_area=800&d_crop=rice&d_area=600")
FULL = "loc=1&date=2024-06-15&" + SUMMER
CASES = ["", FULL, "loc=10&date=2023-01-15&" + SUMMER, "loc=1&date=2023-04-10&a_crop=wheat&a_area=900",
         FULL + "&scenario=drought", FULL + "&scenario=custom&budget=0",
         FULL + "&scenario=custom&budget=999999999", FULL + "&price=0", "loc=1", "date=2024-06-15",
         "loc=1&date=2024-06-15", "loc=&date=&a_crop=&a_area=", "a_crop=rice&a_area=100", "scenario=drought&price=1",
         "date=1999-01-01&loc=99&a_area=-5&b_area=abc&c_crop=banana&budget=nan&price=inf&scenario=x"]
RESULT_PAGES = ["/", "/allocation", "/compare", "/economics"]


@pytest.fixture
def client():
    return app.test_client()


@pytest.mark.parametrize("query", CASES)
@pytest.mark.parametrize("path", PAGES)
def test_pages_render(client, path, query):
    url = path + (("&" if "?" in path else "?") + query if query else "")
    response = client.get(url)
    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert "Traceback" not in html and ">nan" not in html


def test_bad_input_is_reported_and_escaped(client):
    html = client.get("/?a_area=-5&date=<script>alert(1)</script>").get_data(as_text=True)
    assert "Field A area" in html and "Date must be between" in html
    assert "<script>" not in html


def test_choices_follow_between_pages(client):
    html = client.get("/allocation?loc=10&date=2024-06-15&scenario=drought&b_crop=rice&b_area=250").get_data(as_text=True)
    assert "/economics?loc=10&amp;mode=history&amp;date=2024-06-15&amp;scenario=drought&amp;b_crop=rice&amp;b_area=250" in html


@pytest.mark.parametrize("path", RESULT_PAGES + ["/fields"])
def test_first_visit_is_empty(client, path):
    html = client.get(path).get_data(as_text=True)
    assert "Not selected" in html and "No data entered yet" in html
    assert 'role="alert"' not in html and "Download plan" not in html and "Export CSV" not in html
    if path in RESULT_PAGES:
        assert "Enter your data" in html and "EGP/day" not in html and "L/day" not in html


def test_input_form_starts_blank(client):
    html = client.get("/fields").get_data(as_text=True)
    assert " selected>" not in html
    assert 'name="date" id="date-input" value=""' in html and "checked" in html
    assert all(f'name="{k}_area" value=""' in html for k in "abcd")


@pytest.mark.parametrize("path", ["/plan.csv", "/compare.csv"])
def test_nothing_to_export_before_input(client, path):
    response = client.get(path)
    assert response.status_code == 302 and response.headers["Location"] == "/fields"


def test_one_field_is_enough(client):
    query = "loc=1&date=2024-06-15&a_crop=&a_area=&c_crop=rice&c_area=300"
    html = client.get("/fields?" + query).get_data(as_text=True)
    assert 'role="alert"' not in html
    rows = list(csv.DictReader(io.StringIO(client.get("/plan.csv?" + query).get_data(as_text=True))))
    assert [r["field"] for r in rows] == ["Field C"]
    for path in RESULT_PAGES:
        assert "No data entered yet" not in client.get(f"{path}?{query}").get_data(as_text=True)


@pytest.mark.parametrize("query, message", [
    ("loc=&date=2024-06-15&a_crop=rice&a_area=5", "Choose a location."),
    ("loc=1&date=&a_crop=rice&a_area=5", "Choose a date."),
    ("loc=1&date=2024-06-15", "at least one field"),
    ("loc=1&date=2024-06-15&b_crop=rice", "Field B: enter the area."),
    ("loc=1&date=2024-06-15&b_area=40", "Field B: choose a crop."),
])
def test_missing_input_is_explained(client, query, message):
    assert message in client.get("/fields?" + query).get_data(as_text=True)


@pytest.mark.parametrize("loc", list(data.LOCATIONS))
def test_plan_csv_adds_up(client, loc):
    text = client.get(f"/plan.csv?loc={loc}&date=2024-06-15&{SUMMER}&scenario=normal").get_data(as_text=True)
    rows = list(csv.DictReader(io.StringIO(text)))
    assert len(rows) == 4
    required = sum(float(r["required_L"]) for r in rows)
    assert sum(float(r["allocated_L"]) for r in rows) == pytest.approx(0.8 * required, abs=0.2)
    for r in rows:
        assert float(r["required_L"]) == pytest.approx(float(r["predicted_mm_day"]) * float(r["area_m2"]), rel=1e-3)


def test_comparison_csv(client):
    rows = list(csv.DictReader(io.StringIO(client.get("/compare.csv?" + FULL).get_data(as_text=True))))
    assert len(rows) == 6
    for a, b in zip(rows[::2], rows[1::2]):
        assert float(a["allocated_L"]) == pytest.approx(float(b["allocated_L"]), abs=0.2)


def upload(client, content, name="photo.jpg"):
    return client.post("/image-analysis", data={"photo": (io.BytesIO(content), name)},
                       content_type="multipart/form-data")



def test_image_upload(client):
    buffer = io.BytesIO()

    project_root = Path(__file__).resolve().parents[2]

    sample_image = (
        project_root
        / "data/raw/computer_vision/fruits_fresh_rotten/valid/images/"
        / "20190809_115815_jpg.rf.977f17cf8a87cae32eb3073aa885a689.jpg"
    )

    assert sample_image.is_file(), f"Missing test image: {sample_image}"

    with Image.open(sample_image) as source:
        source.convert("RGB").save(buffer, "JPEG")

    html = upload(client, buffer.getvalue()).get_data(as_text=True)

    assert "% confidence" in html
    assert "data:image/jpeg;base64," in html


def test_image_errors(client):
    assert "could not be read" in upload(client, b"not an image").get_data(as_text=True)
    assert "Choose an image" in client.post("/image-analysis", data={}).get_data(as_text=True)
    too_big = upload(client, b"0" * (5 * 1024 * 1024))
    assert too_big.status_code == 413 and "larger than 4 MB" in too_big.get_data(as_text=True)


def test_team_file_has_no_row_out_of_season_but_the_model_still_answers(client):
    assert data.prediction(1, "2024-06-15", "wheat") is None
    assert data.prediction(1, "2024-06-15", "rice")["predicted_mm"] > 0
    html = client.get("/fields?loc=1&mode=history&date=2024-06-15&a_crop=wheat&a_area=100&b_crop=rice&b_area=100").get_data(as_text=True)
    assert "Field A (Wheat)</strong> is outside its usual season" in html and "Field B (Rice)</strong> is outside" not in html
    assert "Total requirement" in html and "Off season: assumed stage" in html


def test_every_crop_handles_available_and_incomplete_weather_dates(client):
    for crop in data.CROPS:
        for date in (
            "2023-01-01",
            "2023-01-05",
            "2023-04-10",
            "2023-08-20",
            "2023-12-31",
            "2024-10-11",
        ):
            html = client.get(
                f"/allocation?loc=3&mode=history&date={date}"
                f"&a_crop={crop}&a_area=100"
            ).get_data(as_text=True)

            lowered = html.lower()

            assert "traceback" not in lowered, (crop, date)
            assert "nan" not in lowered.replace("financ", ""), (crop, date)

            assert (
                "required water" in lowered
                or "required preceding weather history" in lowered
            ), (crop, date)



def test_fields_does_not_run_allocator(client, monkeypatch):
    def unexpected_allocation(*args, **kwargs):
        pytest.fail("The prediction-only fields page called the allocator.")

    monkeypatch.setattr(app_module, "allocate", unexpected_allocation)

    response = client.get(
        "/fields?loc=1&date=2024-06-15&a_crop=rice&a_area=100"
    )

    assert response.status_code == 200
    assert "Total requirement" in response.get_data(as_text=True)


def test_allocation_page_still_runs_allocator(client, monkeypatch):
    calls = []
    original_allocate = app_module.allocate

    def tracked_allocation(*args, **kwargs):
        calls.append(True)
        return original_allocate(*args, **kwargs)

    monkeypatch.setattr(app_module, "allocate", tracked_allocation)

    response = client.get(
        "/allocation?loc=1&date=2024-06-15&a_crop=rice&a_area=100"
    )

    assert response.status_code == 200
    assert calls


def test_image_evaluation_loads_held_out_test_report(client, monkeypatch, tmp_path):
    report_path = tmp_path / "test_metrics.json"
    report_path.write_text(json.dumps({
        "model": "YOLO11n-seg",
        "split": "test",
        "classes": [
            "Fresh apple", "Fresh banana", "Fresh orange",
            "Rotten apple", "Rotten banana", "Rotten orange",
        ],
        "box": {
            "precision": 0.9650, "recall": 0.8814,
            "mAP50": 0.9244, "mAP50_95": 0.8670,
        },
        "mask": {
            "precision": 0.9406, "recall": 0.8586,
            "mAP50": 0.8824, "mAP50_95": 0.8319,
        },
    }), encoding="utf-8")

    monkeypatch.setattr(app_module, "VISION_METRICS_PATH", report_path)

    response = client.get("/model-evaluation?tab=image")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "96.50%" in html
    assert "94.06%" in html
    assert "held-out test split" in html
    assert "Best training epoch" not in html


def test_image_evaluation_explains_missing_test_report(client, monkeypatch, tmp_path):
    monkeypatch.setattr(
        app_module,
        "VISION_METRICS_PATH",
        tmp_path / "missing_test_metrics.json",
    )

    response = client.get("/model-evaluation?tab=image")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert "Test metrics are not available yet" in html
    assert "Best training epoch" not in html


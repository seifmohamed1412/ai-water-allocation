import re
import string
from pathlib import Path

import pytest

import app as app_module
from core.i18n_ar import ARABIC

ROOT = Path(__file__).resolve().parents[1]
QUERY = "loc=1&mode=history&date=2024-06-15&a_crop=rice&a_area=150&b_crop=maize&b_area=200&lang=ar"
PAGES = ["/", "/fields", "/allocation", "/compare", "/economics", "/image-analysis", "/model-evaluation",
         "/model-evaluation?tab=image", "/about"]
STRING = r"""("(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')"""


@pytest.fixture()
def client():
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


def used_texts():
    found = set()
    for path in (ROOT / "templates").glob("*.html"):
        for m in re.finditer(r"\b_\(\s*" + STRING, path.read_text(encoding="utf-8")):
            found.add(m.group(1)[1:-1].replace('\\"', '"').replace("\\'", "'"))
    for m in re.finditer(r"\bt\(\s*" + STRING, (ROOT / "app.py").read_text(encoding="utf-8")):
        found.add(m.group(1)[1:-1].replace('\\"', '"'))
    return found


def test_every_text_has_an_arabic_version():
    missing = sorted(k for k in used_texts() if k not in ARABIC)
    assert not missing, missing


def test_placeholders_match():
    names = lambda text: sorted(f for _, f, _, _ in string.Formatter().parse(text) if f)
    for source, arabic in ARABIC.items():
        assert names(source) == names(arabic), source


@pytest.mark.parametrize("path", PAGES)
def test_arabic_pages_are_right_to_left(client, path):
    url = path + ("&" if "?" in path else "?") + QUERY
    html = client.get(url).get_data(as_text=True)
    assert '<html lang="ar" dir="rtl">' in html and "Traceback" not in html
    assert "lang=ar" in html  # the choice follows the user to the other pages


def test_english_is_the_default_and_has_no_language_tag_in_links(client):
    html = client.get("/economics?loc=1&mode=history&date=2024-06-15&a_crop=rice&a_area=150").get_data(as_text=True)
    assert '<html lang="en" dir="ltr">' in html and "lang=ar" in html  # only the switcher points to Arabic
    assert html.count("lang=ar") == 1


def test_switcher_keeps_the_other_choices(client):
    html = client.get("/model-evaluation?tab=image&lang=ar").get_data(as_text=True)
    assert 'href="/model-evaluation?tab=image" lang="en"' in html  # back to English keeps the tab
    assert 'href="/model-evaluation?lang=ar&amp;tab=image" lang="ar"' in html


def test_arabic_texts_replace_english(client):
    html = client.get("/economics?" + QUERY).get_data(as_text=True)
    for word in ("\u0627\u0644\u062d\u0642\u0644 A", "\u0637\u0646\u0637\u0627", "\u0627\u0644\u0623\u0631\u0632", "\u064a\u0648\u0646\u064a\u0648"):
        assert word in html
    assert "التكلفة النقدية غير متاحة" in html
    assert "التكلفة النقدية غير متاحة" in html
    for word in ("Water cost", "Per-Field Cost Breakdown", "Total<"):
        assert word not in html

def test_arabic_errors(client):
    html = client.get("/?lang=ar&a_area=-5&date=<script>").get_data(as_text=True)
    assert "يجب أن تكون قيمة" in html and "<script>" not in html

"""Daily weather from NASA POWER, the source the model was trained on (free, no key).

NASA POWER publishes a few days late, so "today" means the latest day with complete data.
"""
import datetime as dt
import json
import time
import urllib.error
import urllib.parse
import urllib.request

from . import et0 as fao
from .model import META

URL = "https://power.larc.nasa.gov/api/temporal/daily/point"
PARAMETERS = ["T2M", "T2M_MAX", "T2M_MIN", "RH2M", "WS2M", "ALLSKY_SFC_SW_DWN", "PRECTOTCORR"]
FILL = -990  # NASA marks missing values as -999
CACHE_SECONDS = 3 * 3600
_cache = {}


class WeatherError(Exception):
    pass


def _get(url, params, timeout=30):
    full = url + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(full, headers={"User-Agent": "ai-water-dashboard"})
    for attempt in (1, 2):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, ValueError, OSError) as error:
            if attempt == 2:
                raise WeatherError("the weather service did not answer.") from error
            time.sleep(0.5)


def parse(payload, loc):
    """{date: weather} from a NASA POWER daily answer. Days with a missing value are left out.

    The reference evaporation ET0_mm is calculated here with FAO-56, as in the team's dataset.
    """
    try:
        series = payload["properties"]["parameter"]
        keys = sorted(series["T2M"])
    except (KeyError, TypeError):
        raise WeatherError("the weather service sent an unexpected answer.") from None
    place = META["locations"][str(loc)]
    out = {}
    for key in keys:
        values = {name: series.get(name, {}).get(key) for name in PARAMETERS}
        if any(v is None or v <= FILL for k, v in values.items() if k != "PRECTOTCORR") or \
                values["PRECTOTCORR"] is None or values["PRECTOTCORR"] <= FILL:
            continue
        day = dt.datetime.strptime(key, "%Y%m%d").date()
        out[day] = {
            "Tmean": values["T2M"], "RH": values["RH2M"], "Rs": values["ALLSKY_SFC_SW_DWN"],
            "wind_2m": values["WS2M"], "rain_mm": values["PRECTOTCORR"],
            "ET0_mm": fao.et0(values["T2M"], values["T2M_MAX"], values["T2M_MIN"], values["RH2M"],
                              values["WS2M"], values["ALLSKY_SFC_SW_DWN"], place["elev_m"], place["lat"],
                              day.timetuple().tm_yday),
        }
    return out


def _request(loc, start, end):
    place = META["locations"][str(loc)]
    return parse(_get(URL, {"parameters": ",".join(PARAMETERS), "community": "AG", "longitude": place["lon"],
                            "latitude": place["lat"], "start": start.strftime("%Y%m%d"),
                            "end": end.strftime("%Y%m%d"), "format": "JSON"}), loc)


def recent(loc, today, days=7):
    """The `days` latest complete days up to yesterday, as {date: weather}.

    The last key is the latest day NASA has published; the requirement is then predicted for the day after it.
    """
    key = (loc, today)
    hit = _cache.get(key)
    if hit and time.time() - hit[0] < CACHE_SECONDS:
        return hit[1]
    got = _request(loc, today - dt.timedelta(days=30), today)
    for last in sorted(got, reverse=True):
        wanted = [last - dt.timedelta(days=k) for k in range(days - 1, -1, -1)]
        if all(d in got for d in wanted):
            result = {d: got[d] for d in wanted}
            _cache.clear()
            _cache[key] = (time.time(), result)
            return result
    raise WeatherError("NASA POWER has no recent complete week for this location.")


def between(loc, start, end):
    """Weather for a past period, one year per request; used by tools/compare_weather.py."""
    out, day = {}, start
    while day <= end:
        stop = min(day + dt.timedelta(days=365), end)
        out.update(_request(loc, day, stop))
        day = stop + dt.timedelta(days=1)
    return out

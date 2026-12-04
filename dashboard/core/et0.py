"""FAO-56 Penman-Monteith reference evapotranspiration for one day (G = 0)."""
import math


def wind_at_2m(speed_10m):
    """FAO-56 equation 47."""
    return speed_10m * 4.87 / math.log(67.8 * 10 - 5.42)


def _saturation(t):
    return 0.6108 * math.exp(17.27 * t / (t + 237.3))


def et0(tmean, tmax, tmin, rh, wind_2m, rs, elev, lat, day_of_year):
    """Temperatures in °C, humidity in %, wind in m/s, solar radiation in MJ/m²/day; result in mm/day."""
    pressure = 101.3 * ((293 - 0.0065 * elev) / 293) ** 5.26
    gamma = 0.000665 * pressure
    es = (_saturation(tmax) + _saturation(tmin)) / 2
    ea = es * rh / 100
    slope = 4098 * _saturation(tmean) / (tmean + 237.3) ** 2
    phi = math.radians(lat)
    distance = 1 + 0.033 * math.cos(2 * math.pi * day_of_year / 365)
    declination = 0.409 * math.sin(2 * math.pi * day_of_year / 365 - 1.39)
    sunset = math.acos(-math.tan(phi) * math.tan(declination))
    ra = 24 * 60 / math.pi * 0.0820 * distance * (
        sunset * math.sin(phi) * math.sin(declination) + math.cos(phi) * math.cos(declination) * math.sin(sunset))
    clear_sky = (0.75 + 2e-5 * elev) * ra
    long_wave = (4.903e-9 * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2 * (0.34 - 0.14 * math.sqrt(ea))
                 * (1.35 * min(rs / clear_sky, 1.0) - 0.35))
    net = 0.77 * rs - long_wave
    value = (0.408 * slope * net + gamma * 900 / (tmean + 273) * wind_2m * (es - ea)) / (
        slope + gamma * (1 + 0.34 * wind_2m))
    return max(value, 0.0)

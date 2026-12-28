# === Stage 22: Золотой час ===
# Project: PhotoWalks
import math
from datetime import datetime, timedelta

def _isolate_latitude(latitude):
    return abs(latitude)

def _isolate_longitude_for_dawn(dawn_time):
    return abs(dawn_time.hour)

def _golden_hour_factor(latitude):
    return 0.834 + 0.374 * math.cos(math.radians(latitude))

def _day_length_factor(latitude, day_of_year):
    return 0.372 + 0.628 * math.sin(math.radians(23.45) * math.cos(math.radians(360 * (284 + day_of_year) / 365)))

def _sunrise_sunset_factor(latitude, day_of_year):
    return 0.5 + 0.5 * _day_length_factor(latitude, day_of_year)

def _dawn_dusk_factor(latitude):
    return 0.5 + 0.5 * math.cos(math.radians(_isolate_latitude(latitude)) * math.cos(math.radians(18.5)))

def _sun_angle_factor(latitude, day_of_year, time_of_day):
    solar_noon = 12 - _isolate_longitude_for_dawn(datetime.now().time()) / 15
    hour_angle = (time_of_day - solar_noon) * 15
    declination = 23.45 * math.sin(math.radians(360 * (284 + day_of_year) / 365))
    zenith = 90 - latitude + declination
    return max(0, math.cos(math.radians(hour_angle)) * math.cos(math.radians(zenith)))

def calculate_golden_hour(latitude, day_of_year):
    sunrise = 6 + _sunrise_sunset_factor(latitude, day_of_year)
    sunset = 18 - _sunrise_sunset_factor(latitude, day_of_year)
    dawn = sunrise + _dawn_dusk_factor(latitude)
    dusk = sunset - _dawn_dusk_factor(latitude)
    morning = dawn + timedelta(hours=_golden_hour_factor(latitude) * _sun_angle_factor(latitude, day_of_year, dawn))
    evening = dusk - timedelta(hours=_golden_hour_factor(latitude) * _sun_angle_factor(latitude, day_of_year, dusk))
    return (morning, evening)

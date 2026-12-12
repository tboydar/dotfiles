#!/bin/python
# -*- coding: utf-8 -*-

# Procedure
# Surf to https://openweathermap.org/city
# Fill in your CITY
# e.g. Antwerp Belgium
# Check url
# https://openweathermap.org/city/2803138
# you will the city code at the end
# create an account on this website
# create an api key (free)
# LANG included thanks to krive001 on discord


import os

API_KEY = os.environ.get("OPENWEATHER_API_KEY")
if not API_KEY:
    raise SystemExit(0)

import requests

CITY = "2803138"
UNITS = "metric"
UNIT_KEY = "C"
LANG = "en"

try:
    response = requests.get(
        "https://api.openweathermap.org/data/2.5/weather",
        params={"id": CITY, "lang": LANG, "appid": API_KEY, "units": UNITS},
        timeout=10,
        allow_redirects=False,
    )
    response.raise_for_status()
    data = response.json()
    current = data["weather"][0]["description"].capitalize()
    temp = int(float(data["main"]["temp"]))
    print("{}, {} °{}".format(current, temp, UNIT_KEY))
except (requests.RequestException, ValueError, TypeError, IndexError, KeyError):
    print("Weather unavailable")

#!/usr/bin/env python3
"""
Weather CLI - Get current weather and forecasts from wttr.in
Made in discord.gg/codeshare · astra-dev.com.tr
"""

import json
import sys
import urllib.request
import urllib.error
from datetime import datetime


def fetch_weather(city: str, format_type: str = "json") -> dict:
    city_encoded = urllib.parse.quote(city)
    url = f"https://wttr.in/{city_encoded}?format=j1"
    req = urllib.request.Request(url, headers={"User-Agent": "weather-cli/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        print(f"Error: HTTP {e.code} for '{city}'")
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"Error: Could not connect. {e.reason}")
        sys.exit(1)


def import_parse():
    import urllib.parse
    return urllib.parse


urllib.parse = import_parse()


def wind_direction(deg: int) -> str:
    dirs = ["N","NE","E","SE","S","SW","W","NW"]
    return dirs[round(deg / 45) % 8]


def weather_icon(code: int) -> str:
    icons = {
        113: "☀️ ", 116: "⛅", 119: "☁️ ", 122: "☁️ ",
        143: "🌫️", 176: "🌦️", 179: "🌨️", 182: "🌧️",
        185: "🌧️", 200: "⛈️ ", 227: "❄️ ", 230: "❄️ ",
        248: "🌫️", 260: "🌫️", 263: "🌦️", 266: "🌧️",
        281: "🌧️", 284: "🌧️", 293: "🌦️", 296: "🌧️",
        299: "🌧️", 302: "🌧️", 305: "🌧️", 308: "🌧️",
        311: "🌧️", 314: "🌧️", 317: "🌨️", 320: "🌨️",
        323: "🌨️", 326: "🌨️", 329: "❄️ ", 332: "❄️ ",
        335: "❄️ ", 338: "❄️ ", 350: "🌧️", 353: "🌦️",
        356: "🌧️", 359: "🌧️", 362: "🌨️", 365: "🌨️",
        368: "🌨️", 371: "❄️ ", 374: "🌧️", 377: "🌧️",
        386: "⛈️ ", 389: "⛈️ ", 392: "⛈️ ", 395: "❄️ ",
    }
    return icons.get(code, "🌡️")


def show_current(data: dict, city: str):
    cur = data["current_condition"][0]
    area = data["nearest_area"][0]
    area_name = area["areaName"][0]["value"]
    country = area["country"][0]["value"]

    temp_c = int(cur["temp_C"])
    temp_f = int(cur["temp_F"])
    feels_c = int(cur["FeelsLikeC"])
    desc = cur["weatherDesc"][0]["value"]
    code = int(cur["weatherCode"])
    humidity = cur["humidity"]
    wind_kmph = cur["windspeedKmph"]
    wind_deg = int(cur["winddirDegree"])
    vis = cur["visibility"]
    uv = cur["uvIndex"]

    icon = weather_icon(code)
    print(f"\n{icon} Weather in {area_name}, {country}")
    print("─" * 40)
    print(f"  Condition : {desc}")
    print(f"  Temp      : {temp_c}°C / {temp_f}°F")
    print(f"  Feels like: {feels_c}°C")
    print(f"  Humidity  : {humidity}%")
    print(f"  Wind      : {wind_kmph} km/h {wind_direction(wind_deg)}")
    print(f"  Visibility: {vis} km")
    print(f"  UV Index  : {uv}")
    print()


def show_forecast(data: dict):
    print("📅 3-Day Forecast")
    print("─" * 50)
    for day in data["weather"]:
        date_str = day["date"]
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        day_name = dt.strftime("%A, %b %d")
        max_c = day["maxtempC"]
        min_c = day["mintempC"]
        max_f = day["maxtempF"]
        min_f = day["mintempF"]
        desc = day["hourly"][4]["weatherDesc"][0]["value"]
        code = int(day["hourly"][4]["weatherCode"])
        icon = weather_icon(code)
        rain = day["hourly"][4].get("chanceofrain", "0")
        print(f"  {icon} {day_name}")
        print(f"      {desc}")
        print(f"      High: {max_c}°C/{max_f}°F  Low: {min_c}°C/{min_f}°F  Rain: {rain}%")
        print()


def show_hourly(data: dict):
    print("⏰ Hourly Forecast (Today)")
    print("─" * 50)
    today = data["weather"][0]
    for hour in today["hourly"]:
        t = int(hour["time"]) // 100
        time_str = f"{t:02d}:00"
        desc = hour["weatherDesc"][0]["value"]
        temp_c = hour["tempC"]
        rain = hour.get("chanceofrain", "0")
        code = int(hour["weatherCode"])
        icon = weather_icon(code)
        print(f"  {time_str}  {icon} {temp_c}°C  {desc}  Rain:{rain}%")
    print()


def usage():
    print("""Weather CLI
Usage:
  weather.py <city>              Current weather
  weather.py <city> --forecast   3-day forecast
  weather.py <city> --hourly     Hourly forecast today
  weather.py <city> --all        All info

Examples:
  weather.py Istanbul
  weather.py "New York" --forecast
  weather.py London --all
  weather.py Tokyo --hourly
""")


def main():
    import urllib.parse

    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        usage()
        return

    city = args[0]
    show_forecast_flag = "--forecast" in args or "--all" in args
    show_hourly_flag = "--hourly" in args or "--all" in args

    print(f"Fetching weather for '{city}'...")
    data = fetch_weather(city)

    show_current(data, city)
    if show_forecast_flag:
        show_forecast(data)
    if show_hourly_flag:
        show_hourly(data)


if __name__ == "__main__":
    import urllib.parse
    main()

import requests

from database import create_table, get_readings, save_reading

FLOOD_URL = "https://flood-api.open-meteo.com/v1/flood"

TOWNS = {
    "Rishikesh": (30.10, 78.35),
    "Haridwar": (29.95, 78.15),
}


def get_river_flow(latitude, longitude):
    place = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "river_discharge",
        "forecast_days": 7,
    }
    response = requests.get(FLOOD_URL, params=place, timeout=10)
    response.raise_for_status()
    daily = response.json()["daily"]
    return zip(daily["time"], daily["river_discharge"])


try:
    create_table()
    for town, (latitude, longitude) in TOWNS.items():
        for date, flow in get_river_flow(latitude, longitude):
            save_reading(town, date, flow)

    for town, date, flow in get_readings():
        print(f"{town} | {date} | {flow} m³/s")
except requests.RequestException:
    print("Could not get river data. Check your internet.")
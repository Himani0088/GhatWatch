import requests

FLOOD_URL = "https://flood-api.open-meteo.com/v1/flood"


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
    print("Ganga at Haridwar")
    for date, flow in get_river_flow(29.95, 78.15):
        print(f"{date}: {flow} m³/s")
except requests.RequestException:
    print("Could not get river data. Check your internet.")
import requests

url = "https://flood-api.open-meteo.com/v1/flood"

for latitude in [30.00, 30.05, 30.10, 30.15, 30.20]:
    for longitude in [78.20, 78.25, 78.30, 78.35]:
        place = {
            "latitude": latitude,
            "longitude": longitude,
            "daily": "river_discharge",
            "forecast_days": 1,
        }
        response = requests.get(url, params=place, timeout=10)
        flow = response.json()["daily"]["river_discharge"][0]
        print(latitude, longitude, flow)
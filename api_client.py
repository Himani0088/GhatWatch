import requests

FLOOD_URL = "https://flood-api.open-meteo.com/v1/flood"


def get_past_flows(latitude, longitude, month):
    place = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "river_discharge",
        "start_date": "2002-01-01",
        "end_date": "2021-12-31",
    }
    response = requests.get(FLOOD_URL, params=place, timeout=30)
    response.raise_for_status()
    daily = response.json()["daily"]

    past_flows = []
    for date, flow in zip(daily["time"], daily["river_discharge"]):
        if date[5:7] == month and flow is not None:
            past_flows.append(flow)
    return past_flows

import requests

from database import create_table, get_readings, save_reading
from api_client import get_past_flows
from analyzer import get_risk_level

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

    response = requests.get(FLOOD_URL, params=place, timeout=30)
    response.raise_for_status()

    daily = response.json()["daily"]

    return zip(daily["time"], daily["river_discharge"])


def main():
    create_table()

    # Store historical data in memory to avoid repeated API calls.
    historical_cache = {}

    for town, (latitude, longitude) in TOWNS.items():

        print(f"\nFetching data for {town}...")

        try:
            forecast = get_river_flow(latitude, longitude)

            for date, flow in forecast:

                if flow is None:
                    print(f"{date}: Discharge data unavailable")
                    continue

                # Save the forecast reading.
                save_reading(town, date, flow)

                # Extract month from date (example: 2026-12-26 -> 12).
                month = date[5:7]

                # Fetch historical data only once per month per town.
                cache_key = (town, month)

                if cache_key not in historical_cache:
                    historical_cache[cache_key] = get_past_flows(
                    latitude, longitude, month
                    )

                past_flows = historical_cache[cache_key]

                # Calculate monitoring level.
                risk = get_risk_level(flow, past_flows)

                print(
                    f"{date} | "
                    f"Flow: {flow:.2f} m³/s | "
                    f"Monitoring level: {risk}"
                )

        except requests.RequestException as error:
            print(f"Could not fetch data for {town}: {error}")

        except ValueError as error:
            print(f"Could not analyse data for {town}: {error}")

    print("\n--- Saved Database Readings ---")

    for town, date, flow in get_readings():
        print(f"{town} | {date} | {flow} m³/s")


if __name__ == "__main__":
    main()

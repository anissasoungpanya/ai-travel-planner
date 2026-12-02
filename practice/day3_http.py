import httpx
from pprint import pprint

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
WAIKIKI = (21.2782, -157.8285)

def get_forecast(lat, lng, days=3):
    params = {
        "latitude": lat,
        "longitude": lng,
        "daily": "precipitation_probability_max",
        "timezone": "Pacific/Honolulu",
        "forecast_days": days,
    }
    response = httpx.get(FORECAST_URL, params=params, timeout=10.0)
    print("Status:", response.status_code)
    response.raise_for_status()
    return response.json()

def main():
    lat, lng = WAIKIKI
    data = get_forecast(lat, lng)
    pprint(data)

    daily = data["daily"]
    unit = data["daily_units"]["precipitation_probability_max"]

    for date, rain in zip(daily["time"], daily["precipitation_probability_max"]):
        print(f"{date} has a {rain}{unit} chance of rain")

if __name__ == "__main__":
    main()
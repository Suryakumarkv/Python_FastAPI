"""Weather app using the free Open-Meteo API (no API key required)."""

import requests
from fastapi import FastAPI

app = FastAPI()

# Latitude/longitude pairs for example cities (lowercase keys)
CITIES = {
    "london": (51.5074, -0.1278),
    "new york": (40.7128, -74.0060),
    "tokyo": (35.6895, 139.6917),
}


@app.get("/health")
async def health():
    """Simple liveness probe."""
    return {"status": "ok"}


@app.get("/weather/{city}")
async def weather(city: str):
    """Return current weather for *city* via the free Open-Meteo API."""
    city_lower = city.lower()
    lat, lon = CITIES.get(city_lower)
    if lat is None:
        return {"error": f"City '{city}' not found in the supported list."}

    url = (
        "https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}&current_weather=true"
    )
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        cw = data.get("current_weather", {})
        return {
            "city": city,
            "temperature": cw.get("temperature"),
            "feels_like": cw.get("apparent_temperature"),
            "humidity": cw.get("relative_humidity"),
            "wind_speed": cw.get("windspeed"),
            "pressure": cw.get("pressure"),
        }
    except Exception as exc:
        return {"error": str(exc)}


@app.get("/weather/live")
async def live_feed():
    """Return live current weather for all supported cities.

    Each entry contains temperature, feels_like, humidity, wind speed, and pressure
    from the free Open-Meteo API. Returns ``{cities: {...}}``.
    """
    results = {}
    for city, (lat, lon) in CITIES.items():
        url = (
            "https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}&current_weather=true"
        )
        try:
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            cw = data.get("current_weather", {})
            results[city] = {
                "temperature": cw.get("temperature"),
                "feels_like": cw.get("apparent_temperature"),
                "humidity": cw.get("relative_humidity"),
                "wind_speed": cw.get("windspeed"),
                "pressure": cw.get("pressure"),
            }
        except Exception as exc:
            results[city] = {"error": str(exc)}
    return {"cities": results}

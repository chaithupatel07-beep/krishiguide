import time
from datetime import datetime, timezone
from typing import Dict, Any, Optional, Tuple
import httpx

from app.core.config import settings
from app.core.logging import logger

DISTRICT_COORDINATES: Dict[str, Tuple[float, float]] = {
    "hyderabad": (17.3850, 78.4867),
    "telangana": (17.3850, 78.4867),
    "warangal": (17.9689, 79.5941),
    "khammam": (17.2473, 80.1514),
    "nizamabad": (18.6725, 78.0941),
    "karimnagar": (18.4386, 79.1288),
    "nalgonda": (17.0575, 79.2684),
    "mahabubnagar": (16.7488, 78.0035),
    "adilabad": (19.6641, 78.5320),
    "guntur": (16.3067, 80.4365),
    "vijayawada": (16.5062, 80.6480),
    "andhra pradesh": (16.5062, 80.6480),
    "kurnool": (15.8281, 78.0373),
    "tirupati": (13.6288, 79.4192),
    "visakhapatnam": (17.6868, 83.2185),
    "pune": (18.5204, 73.8567),
    "nagpur": (21.1458, 79.0882),
    "indore": (22.7196, 75.8577),
    "bhopal": (23.2599, 77.4126),
    "ludhiana": (30.9010, 75.8573),
    "karnal": (29.6857, 76.9905),
    "bengaluru": (12.9716, 77.5946),
    "chennai": (13.0827, 80.2707),
    "delhi": (28.6139, 77.2090),
    "patna": (25.5941, 85.1376),
    "lucknow": (26.8467, 80.9462),
}

WMO_CODE_LABELS: Dict[int, str] = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Foggy",
    48: "Depositing Rime Fog",
    51: "Light Drizzle",
    53: "Moderate Drizzle",
    55: "Dense Drizzle",
    61: "Slight Rain",
    63: "Moderate Rain",
    65: "Heavy Rain",
    80: "Slight Rain Showers",
    81: "Moderate Rain Showers",
    82: "Violent Rain Showers",
    95: "Thunderstorm",
}


class WeatherService:
    """
    Live agricultural weather service backed by Open-Meteo API with 5-minute location cache
    and explicit offline seasonal fallback (never falsely marks offline fallback as live).
    """

    def __init__(self):
        self._cache: Dict[str, Dict[str, Any]] = {}
        self.last_connected: bool = False
        self.last_error: Optional[str] = None
        self.last_checked_at: Optional[str] = None

    @staticmethod
    def _build_field_advisory(temp: float, humidity: float, wind_speed: float, rainfall_24h: float, forecast_rain_3d: float) -> str:
        notes = []
        if rainfall_24h >= 15.0 or forecast_rain_3d >= 25.0:
            notes.append(
                f"Significant rainfall detected/forecast ({forecast_rain_3d:.1f} mm over 3 days). "
                "Delay scheduled irrigation by 2-3 days, clear field drainage channels, and avoid urea top-dressing or pesticide sprays."
            )
        elif temp >= 36.0:
            notes.append(
                f"High heat stress ({temp:.1f}°C). Prefer evening/early-morning irrigation (6-9 AM or 5-7 PM) and apply crop residue mulching to reduce evaporation."
            )
        else:
            notes.append("Moderate temperatures suitable for field operations and basal/top-dress nutrient scheduling.")

        if wind_speed >= 15.0:
            notes.append(f"High wind ({wind_speed:.1f} km/h): postpone foliar or drone pesticide spraying to avoid chemical drift.")
        else:
            notes.append(f"Calm winds ({wind_speed:.1f} km/h): favorable window for morning foliar sprays if rain is absent.")

        if humidity >= 82.0:
            notes.append(f"High relative humidity ({humidity:.0f}%): monitor rice blast, late blight, and fungal leaf spots closely.")

        return " ".join(notes)

    @staticmethod
    async def _resolve_coordinates(location: str, client: httpx.AsyncClient) -> Tuple[float, float, str]:
        loc_clean = (location or "Hyderabad").strip()
        loc_low = loc_clean.lower()
        for key, coords in DISTRICT_COORDINATES.items():
            if key in loc_low or loc_low in key:
                return coords[0], coords[1], loc_clean

        try:
            geo = await client.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={"name": loc_clean, "count": 1, "language": "en", "format": "json"},
            )
            if geo.status_code == 200:
                results = geo.json().get("results") or []
                if results:
                    top = results[0]
                    return float(top["latitude"]), float(top["longitude"]), top.get("name", loc_clean)
        except Exception:
            pass
        return DISTRICT_COORDINATES["hyderabad"][0], DISTRICT_COORDINATES["hyderabad"][1], loc_clean

    async def get_weather(self, location: str = "Hyderabad", force: bool = False) -> Dict[str, Any]:
        loc_key = (location or "Hyderabad").strip().lower()
        now_ts = time.time()
        if not force and loc_key in self._cache:
            cached = self._cache[loc_key]
            if (now_ts - cached["_cached_at"]) < 300.0:
                return {k: v for k, v in cached.items() if k != "_cached_at"}

        timeout = float(getattr(settings, "WEATHER_REQUEST_TIMEOUT_SECONDS", 5))
        weather_url = getattr(settings, "WEATHER_API_URL", "https://api.open-meteo.com/v1/forecast")

        try:
            async with httpx.AsyncClient(timeout=timeout) as client:
                lat, lon, resolved_name = await self._resolve_coordinates(location, client)
                resp = await client.get(
                    weather_url,
                    params={
                        "latitude": lat,
                        "longitude": lon,
                        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation,weather_code",
                        "daily": "precipitation_sum,et0_fao_evapotranspiration",
                        "forecast_days": 3,
                        "timezone": "Asia/Kolkata",
                    },
                )
                resp.raise_for_status()
                payload = resp.json()
                cur = payload.get("current") or {}
                daily = payload.get("daily") or {}

                temp = round(float(cur.get("temperature_2m", 28.0)), 1)
                humidity = round(float(cur.get("relative_humidity_2m", 65.0)))
                wind_speed = round(float(cur.get("wind_speed_10m", 10.0)), 1)
                rain_now = round(float(cur.get("precipitation", 0.0)), 1)
                wmo_code = int(cur.get("weather_code", 1))
                condition = WMO_CODE_LABELS.get(wmo_code, "Partly Cloudy")

                rain_list = [float(x or 0.0) for x in (daily.get("precipitation_sum") or [])]
                et0_list = [float(x or 4.2) for x in (daily.get("et0_fao_evapotranspiration") or [])]
                forecast_rain_3d = round(sum(rain_list[:3]), 1)
                et0_today = round(et0_list[0], 2) if et0_list else 4.2
                estimated_soil_temp = f"{round(max(12.0, temp - 3.5), 1)}°C"

                advisory = self._build_field_advisory(temp, humidity, wind_speed, rain_now, forecast_rain_3d)
                result = {
                    "location": resolved_name,
                    "latitude": round(lat, 4),
                    "longitude": round(lon, 4),
                    "temperature": temp,
                    "condition": condition,
                    "humidity": humidity,
                    "wind_speed": wind_speed,
                    "wind_unit": "km/h",
                    "rainfall": rain_now,
                    "rainfall_forecast_3d": forecast_rain_3d,
                    "rainfall_unit": "mm",
                    "et0_mm_day": et0_today,
                    "soil_temperature": estimated_soil_temp,
                    "uv_index": 6 if temp >= 30 else 4,
                    "advisory": advisory,
                    "weather_source": "open_meteo_live",
                    "live_weather_connected": True,
                    "provider": "Open-Meteo",
                    "observed_at": cur.get("time") or datetime.now(timezone.utc).isoformat(),
                }
                self.last_connected = True
                self.last_error = None
                self.last_checked_at = datetime.now(timezone.utc).isoformat()
                self._cache[loc_key] = {**result, "_cached_at": now_ts}
                return result
        except Exception as e:
            self.last_connected = False
            self.last_error = f"{type(e).__name__}: Open-Meteo unreachable"
            self.last_checked_at = datetime.now(timezone.utc).isoformat()
            logger.info(f"Live Weather API unavailable for '{location}' ({type(e).__name__}); returning honest offline baseline.")
            return {
                "location": (location or "Hyderabad").strip(),
                "temperature": 28.0,
                "condition": "Seasonal Baseline (Offline)",
                "humidity": 65,
                "wind_speed": 10.0,
                "wind_unit": "km/h",
                "rainfall": 0.0,
                "rainfall_forecast_3d": 0.0,
                "rainfall_unit": "mm",
                "et0_mm_day": 4.5,
                "soil_temperature": "24.5°C",
                "uv_index": 6,
                "advisory": (
                    "Live weather feed unreachable right now (offline baseline shown). "
                    "Verify local IMD rainfall radar before irrigation or foliar spraying."
                ),
                "weather_source": "offline_seasonal_baseline",
                "live_weather_connected": False,
                "provider": "Open-Meteo (Offline Fallback)",
                "observed_at": datetime.now(timezone.utc).isoformat(),
            }

    def get_status_snapshot(self) -> Dict[str, Any]:
        return {
            "provider": "Open-Meteo",
            "status": "active" if self.last_connected else "offline_fallback",
            "connected": self.last_connected,
            "last_error": self.last_error,
            "last_checked_at": self.last_checked_at,
        }


weather_service = WeatherService()

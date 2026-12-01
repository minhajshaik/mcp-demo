import asyncio
import json
import logging
import os
import socket
import urllib.error
import urllib.parse
import urllib.request

from mcp.server.mcpserver import MCPServer

log = logging.getLogger(__name__)

# Read settings from environment variables, with safe defaults.
BASE_URL = os.environ.get("WEATHER_API_BASE_URL", "https://api.open-meteo.com/v1")
TIMEOUT_SECONDS = float(os.environ.get("WEATHER_TIMEOUT_SECONDS", "10"))


def _fetch_json(url: str) -> dict:
    """Blocking HTTP GET. Runs in a worker thread so the server stays responsive."""
    with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
        return json.loads(response.read().decode("utf-8"))


def register(mcp: MCPServer) -> None:
    @mcp.tool()
    async def get_current_weather(latitude: float, longitude: float) -> dict:
        """Get the current temperature and wind speed for a location, given as latitude and longitude."""
        if not -90 <= latitude <= 90:
            raise ValueError("latitude must be between -90 and 90")
        if not -180 <= longitude <= 180:
            raise ValueError("longitude must be between -180 and 180")

        query = urllib.parse.urlencode(
            {"latitude": latitude, "longitude": longitude, "current_weather": "true"}
        )
        url = f"{BASE_URL}/forecast?{query}"

        try:
            data = await asyncio.to_thread(_fetch_json, url)
        except (TimeoutError, socket.timeout):
            log.warning("Weather API timed out after %ss", TIMEOUT_SECONDS)
            raise ValueError("The weather service timed out. Please try again.")
        except urllib.error.HTTPError as exc:
            # HTTPError is a subclass of URLError, so it must be caught first.
            log.warning("Weather API returned HTTP %s", exc.code)
            raise ValueError(f"The weather service returned an error (HTTP {exc.code}).")
        except urllib.error.URLError as exc:
            if isinstance(exc.reason, TimeoutError):
                log.warning("Weather API timed out after %ss", TIMEOUT_SECONDS)
                raise ValueError("The weather service timed out. Please try again.")
            log.exception("Could not reach the weather service")
            raise ValueError("Could not reach the weather service.")

        current = data.get("current_weather")
        if not current:
            raise ValueError("The weather service returned an unexpected response.")

        return {
            "temperature_c": current.get("temperature"),
            "wind_kmh": current.get("windspeed"),
            "observed_at": current.get("time"),
        }


from datetime import date
from zoneinfo import ZoneInfo

# ======================================================
# General
# ======================================================

TIMEZONE = ZoneInfo("Europe/Warsaw")

TODAY = date.today().isoformat()

REQUEST_TIMEOUT = 10  # seconds
MAX_RETRIES = 3       # for external APIs
RETRY_BACKOFF = 2.0   # seconds

ENTSOE_API_KEY = os.environ.get("ENTSOE_API_KEY", "YOUR_API_KEY_HERE")

ENTSOE_BASE_URL = "https://web-api.tp.entsoe.eu/api"

PL_BIDDING_ZONE = "10YPL-AREA-----S"

ENTSOE_DAY_AHEAD_DOCUMENT = "A44"

OPEN_METEO_BASE_URL = "https://api.open-meteo.com/v1/forecast"

CITIES = {
    "Warsaw": {
        "lat": 52.2297,
        "lon": 21.0122,
    },
    "Poznan": {
        "lat": 52.4064,
        "lon": 16.9252,
    },
}

WEATHER_VARIABLES = [
    "windspeed_10m",
    "shortwave_radiation",
]

# ======================================================
#(for MVP)
# ======================================================
EUR_TO_PLN = 4.4

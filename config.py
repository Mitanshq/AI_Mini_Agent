import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
WEATHER_API_KEY = os.getenv("weather_api")

if not WEATHER_API_KEY:
    raise ValueError(
        "OPENWEATHER_API_KEY not found"
    )
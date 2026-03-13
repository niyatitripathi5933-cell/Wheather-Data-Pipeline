import os
from datetime import datetime, timedelta

# OpenWeatherMap API configuration
API_KEY = os.getenv('WEATHER_API_KEY', 'your_api_key_here')  # Get free key from openweathermap.org
BASE_URL = 'http://api.openweathermap.org/data/2.5/weather'

# Cities to track (Indian cities from sample)
CITIES = [
    {'name': 'Mumbai', 'lat': 19.0760, 'lon': 72.8777},
    {'name': 'Delhi', 'lat': 28.7041, 'lon': 77.1025},
    {'name': 'Bangalore', 'lat': 12.9716, 'lon': 77.5946},
    {'name': 'Chennai', 'lat': 13.0827, 'lon': 80.2707},
    {'name': 'Kolkata', 'lat': 22.5726, 'lon': 88.3639}
]

# Alert thresholds
ALERTS = {
    'high_temp': 30.0,
    'high_humidity': 75
}

# Logging and reports paths
LOGS_DIR = 'logs'
REPORTS_DIR = 'reports'
DB_PATH = 'data/weather_data.db'

# Schedule interval (minutes)
SCHEDULE_INTERVAL = 30

print(f"Config loaded. API key set: {'YES' if API_KEY != 'your_api_key_here' else 'NO (update config.py)'}")
print(f"Tracking {len(CITIES)} cities")


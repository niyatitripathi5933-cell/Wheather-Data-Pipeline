import requests
import time
from datetime import datetime
from config import API_KEY, BASE_URL, CITIES

def fetch_weather_data(city_info):
    """Fetch weather for city using lat/lon (more reliable than city name)"""
    if API_KEY == 'your_api_key_here':
        print("Warning: Using mock data - update API_KEY in config.py")
        return _generate_mock_data(city_info['name'])
    
    params = {
        'lat': city_info['lat'],
        'lon': city_info['lon'],
        'appid': API_KEY,
        'units': 'metric'
    }
    
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        return {
            'timestamp': datetime.fromtimestamp(data['dt']),
            'temperature': data['main']['temp'],
            'humidity': data['main']['humidity'],
            'pressure': data['main']['pressure'],  # hPa already
            'wind_speed': data['wind']['speed'],
            'condition': data['weather'][0]['description']
        }
    except requests.exceptions.RequestException as e:
        print(f"API Error for {city_info['name']}: {e}")
        return None

def fetch_all_cities():
    """Fetch weather for all configured cities"""
    results = {}
    for city in CITIES:
        data = fetch_weather_data(city)
        if data:
            results[city['name']] = data
        time.sleep(1)  # Rate limiting
    return results

def _generate_mock_data(city_name):
    """Mock data for testing without API key"""
    base_temp = {'Mumbai': 28, 'Delhi': 25, 'Bangalore': 24, 'Chennai': 30, 'Kolkata': 27}
    return {
        'timestamp': datetime.now(),
        'temperature': base_temp.get(city_name, 25) + (hash(city_name) % 5 - 2),
        'humidity': 60 + (hash(city_name) % 20),
        'pressure': 1013 + (hash(city_name) % 10 - 5),
        'wind_speed': 3 + (hash(city_name) % 5)/2,
        'condition': 'Clear sky' if hash(city_name) % 3 == 0 else 'Partly cloudy'
    }


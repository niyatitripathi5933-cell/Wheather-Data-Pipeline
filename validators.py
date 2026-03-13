def validate_weather_data(weather_data):
    """Validate weather data quality"""
    errors = []
    
    # Temperature range check
    if not (-50 <= weather_data['temperature'] <= 60):
        errors.append(f"Temperature out of range: {weather_data['temperature']}")
    
    # Humidity 0-100
    if not (0 <= weather_data['humidity'] <= 100):
        errors.append(f"Humidity out of range: {weather_data['humidity']}")
    
    # Pressure 900-1100 hPa
    if not (900 <= weather_data['pressure'] <= 1100):
        errors.append(f"Pressure out of range: {weather_data['pressure']}")
    
    # Wind speed >=0
    if weather_data['wind_speed'] < 0:
        errors.append(f"Wind speed negative: {weather_data['wind_speed']}")
    
    # Required fields
    required = ['temperature', 'humidity', 'pressure', 'wind_speed', 'condition']
    for field in required:
        if field not in weather_data or weather_data[field] is None:
            errors.append(f"Missing field: {field}")
    
    return len(errors) == 0, errors


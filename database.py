import sqlite3
from datetime import datetime
from config import DB_PATH, CITIES

def setup_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS cities (
                        city_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        city_name TEXT NOT NULL UNIQUE,
                        latitude REAL,
                        longitude REAL
                    )''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS weather_data (
                        record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        city_id INTEGER,
                        timestamp TEXT,
                        temperature_c REAL,
                        humidity INTEGER,
                        pressure_hpa REAL,
                        wind_speed_mps REAL,
                        weather_condition TEXT,
                        FOREIGN KEY (city_id) REFERENCES cities (city_id)
                    )''')
    
    for city in CITIES:
        cursor.execute('INSERT OR IGNORE INTO cities (city_name, latitude, longitude) VALUES (?, ?, ?)', 
                       (city['name'], city['lat'], city['lon']))
    
    conn.commit()
    conn.close()
    print(f"DB ready: {DB_PATH}")

def insert_weather_data(city_name, weather_data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT city_id FROM cities WHERE city_name = ?', (city_name,))
    result = cursor.fetchone()
    if not result:
        conn.close()
        return False
    city_id = result[0]
    
    cursor.execute('''INSERT INTO weather_data (city_id, timestamp, temperature_c, humidity, pressure_hpa, wind_speed_mps, weather_condition)
                      VALUES (?, ?, ?, ?, ?, ?, ?)''', 
                   (city_id, str(weather_data['timestamp']), weather_data['temperature'],
                    weather_data['humidity'], weather_data['pressure'], weather_data['wind_speed'], weather_data['condition']))
    conn.commit()
    conn.close()
    return True

def get_recent_weather(days=1):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    query = '''
    SELECT c.city_name, w.temperature_c, w.humidity, w.weather_condition
    FROM weather_data w JOIN cities c ON w.city_id = c.city_id
    ORDER BY w.timestamp DESC LIMIT 20
    '''
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_stats():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM weather_data")
    total = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM cities")
    cities = cursor.fetchone()[0]
    conn.close()
    return {'total_records': total, 'cities': cities}


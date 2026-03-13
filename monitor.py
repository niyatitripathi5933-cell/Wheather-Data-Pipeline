import sqlite3
import requests
from database import get_stats
from config import API_KEY, BASE_URL
from reporter import print_dashboard

def check_db_health():
    """Check database connection"""
    try:
        conn = sqlite3.connect('data/weather_data.db')
        conn.close()
        return True, "OK"
    except Exception as e:
        return False, str(e)

def check_api_health():
    """Check API status"""
    if API_KEY == 'your_api_key_here':
        return True, "Mock mode"
    try:
        params = {'q': 'London', 'appid': API_KEY}
        response = requests.get(BASE_URL, params=params, timeout=5)
        return response.status_code == 200, f"Status: {response.status_code}"
    except:
        return False, "Unreachable"

def run_health_check():
    """Run full health check"""
    db_ok, db_msg = check_db_health()
    api_ok, api_msg = check_api_health()
    
    print("🩺 PIPELINE HEALTH CHECK")
    print("="*40)
    print(f"Database: { '✅' if db_ok else '❌' } - {db_msg}")
    print(f"API:     { '✅' if api_ok else '❌' } - {api_msg}")
    print(f"Records: {get_stats()['total_records']}")
    
    print_dashboard()
    
    return db_ok and api_ok

if __name__ == "__main__":
    run_health_check()


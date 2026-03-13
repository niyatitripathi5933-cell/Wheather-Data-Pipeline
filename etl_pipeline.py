import logging
from datetime import datetime
from config import LOGS_DIR
from api_client import fetch_all_cities
from validators import validate_weather_data
from database import insert_weather_data, setup_database
from reporter import generate_report

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f"{LOGS_DIR}/pipeline.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def run_etl_pipeline():
    """Main ETL pipeline"""
    logger.info("Starting ETL Pipeline...")
    
    # Setup DB
    setup_database()
    
    # Extract
    weather_data = fetch_all_cities()
    logger.info(f"Fetched data for {len(weather_data)} cities")
    
    success_count = 0
    alerts = []
    
    for city_name, data in weather_data.items():
        # Transform & Validate
        is_valid, errors = validate_weather_data(data)
        if not is_valid:
            logger.error(f"Validation failed for {city_name}: {errors}")
            continue
        
        # Check alerts
        if data['temperature'] > 30:
            alerts.append(f"High temp in {city_name}: {data['temperature']}C")
        if data['humidity'] > 75:
            alerts.append(f"High humidity in {city_name}: {data['humidity']}%")
        
        # Load
        if insert_weather_data(city_name, data):
            success_count += 1
            logger.info(f"Loaded data for {city_name}")
    
    logger.info(f"ETL complete: {success_count}/{len(weather_data)} successful")
    
    # Generate report
    generate_report(alerts)
    
    return success_count == len(weather_data)

if __name__ == "__main__":
    run_etl_pipeline()


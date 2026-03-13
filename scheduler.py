import schedule
import time
import threading
from etl_pipeline import run_etl_pipeline
from monitor import run_health_check
from config import SCHEDULE_INTERVAL
from datetime import datetime

def job():
    """Scheduled ETL job"""
    print(f"\n{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Running scheduled ETL...")
    success = run_etl_pipeline()
    if success:
        print("✅ Scheduled run completed successfully")
    else:
        print("❌ Scheduled run had errors")

def start_scheduler():
    """Start scheduler in background"""
    schedule.every(SCHEDULE_INTERVAL).minutes.do(job)
    schedule.every().day.at("00:00").do(run_health_check)  # Daily health check
    
    print(f"🚀 Scheduler started. Runs every {SCHEDULE_INTERVAL}min. Press Ctrl+C to stop.")
    print("💡 Run 'python monitor.py' for health dashboard")
    
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute

if __name__ == "__main__":
    # Initial run
    run_health_check()
    job()
    start_scheduler()


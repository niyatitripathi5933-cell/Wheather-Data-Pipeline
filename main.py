import argparse
import sys
from etl_pipeline import run_etl_pipeline
from monitor import run_health_check
from scheduler import start_scheduler

def main():
    parser = argparse.ArgumentParser(description="Weather Data Pipeline")
    parser.add_argument('--once', action='store_true', help="Run ETL once")
    parser.add_argument('--monitor', action='store_true', help="Run health check")
    parser.add_argument('--schedule', action='store_true', help="Start scheduler")
    
    args = parser.parse_args()
    
    if args.schedule:
        start_scheduler()
    elif args.monitor:
        run_health_check()
    elif args.once:
        success = run_etl_pipeline()
        sys.exit(0 if success else 1)
    else:
        print("Usage: python main.py [--once | --monitor | --schedule]")
        print("Example: python main.py --once")

if __name__ == "__main__":
    main()


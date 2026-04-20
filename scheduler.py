import schedule
import time
from downloader import start_download_task
import threading

def run_scheduler():
    print("Scheduler started. Waiting for 11 PM...")
    # Schedule download at 23:00 (11 PM)
    schedule.every().day.at("23:00").do(start_download_task, scheduled_only=True)

    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    run_scheduler()

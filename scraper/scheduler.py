import logging
from datetime import datetime

from apscheduler.schedulers.blocking import BlockingScheduler

from pipeline import run_pipeline

INTERVAL_MINUTES = 1
MAX_PAGES = 2


def safe_run():
    try:
        run_pipeline(max_pages=MAX_PAGES)
    except Exception:
        logging.exception("Pipeline crashed")


if __name__ == "__main__":
    scheduler = BlockingScheduler()
    scheduler.add_job(
    safe_run,
    "cron",
    hour=6,
    minute=0,
    id="scrape_books",
    max_instances=1,
    coalesce=True,
    misfire_grace_time=3600,
)

    logging.info("Scheduler started: every %s minute(s)", INTERVAL_MINUTES)
    print("Scheduler running. Press Ctrl+C to stop.")

    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logging.info("Scheduler stopped")
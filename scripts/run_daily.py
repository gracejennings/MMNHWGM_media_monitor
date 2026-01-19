import logging

from mmnhwgm_media_monitor.utils.logging import setup_daily_logging

setup_daily_logging()
logger = logging.getLogger(__name__)

logger.info("Starting daily scrape")

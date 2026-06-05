import os
import logging

from celery import Celery
from dotenv import load_dotenv

from app.services.slack_service import send_slack_notification

load_dotenv()

logger = logging.getLogger(__name__)

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery = Celery(
    "tasks",
    broker=REDIS_URL
)


@celery.task(bind=True, max_retries=3, default_retry_delay=10)
def process_notifications(self, lead_data):

    try:
        send_slack_notification(lead_data)
        logger.info(f"Slack notification sent for lead: {lead_data.get('email')}")
        return "Notification Sent"

    except Exception as e:
        logger.error(f"Notification failed for lead {lead_data.get('email')}: {e}")
        raise self.retry(exc=e)
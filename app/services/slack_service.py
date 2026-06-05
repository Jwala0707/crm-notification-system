import os
import logging
import requests

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")


def send_slack_notification(lead):

    if not SLACK_WEBHOOK_URL:
        logger.error("SLACK_WEBHOOK_URL is not set in environment variables")
        raise ValueError("SLACK_WEBHOOK_URL is missing")

    message = {
        "text": f"""
🚀 New Lead Received

👤 Name: {lead['name']}
📧 Email: {lead['email']}
📱 Phone: {lead['phone']}
"""
    }

    try:
        response = requests.post(
            SLACK_WEBHOOK_URL,
            json=message,
            timeout=10
        )
        response.raise_for_status()
        logger.info(f"Slack notification sent successfully. Status: {response.status_code}")
    except requests.exceptions.Timeout:
        logger.error("Slack notification timed out")
        raise
    except requests.exceptions.HTTPError as e:
        logger.error(f"Slack HTTP error: {e} | Response: {response.text}")
        raise
    except requests.exceptions.RequestException as e:
        logger.error(f"Slack request failed: {e}")
        raise
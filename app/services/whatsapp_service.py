import logging

logger = logging.getLogger(__name__)


def send_whatsapp_message(lead):
    """
    WhatsApp notification service.
    Currently a mock implementation.
    Replace with Twilio or Meta WhatsApp API for production use.
    """

    if not lead.get("name") or not lead.get("phone"):
        logger.error("Invalid lead data: 'name' and 'phone' are required")
        raise ValueError("Lead must have 'name' and 'phone' fields")

    # TODO: Replace below with actual WhatsApp API integration
    # Example using Twilio:
    # from twilio.rest import Client
    # client = Client(account_sid, auth_token)
    # client.messages.create(
    #     from_='whatsapp:+14155238886',
    #     body=f"New Lead: {lead['name']} - {lead['phone']}",
    #     to=f"whatsapp:{lead['phone']}"
    # )

    logger.info(f"[MOCK] WhatsApp message sent to {lead['phone']} for lead: {lead['name']}")

    print("\n===== WHATSAPP MESSAGE =====")
    print(f"""
WhatsApp Alert

New Lead:
{lead['name']}
{lead['phone']}
""")
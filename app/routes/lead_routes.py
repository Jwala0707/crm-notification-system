import logging

from fastapi import APIRouter, HTTPException, Depends

from sqlalchemy.orm import Session

from app.schemas import LeadCreate

from app.database import SessionLocal

from app.models import Lead

from app.services.whatsapp_service import send_whatsapp_message

from app.tasks.notification_tasks import process_notifications

logger = logging.getLogger(__name__)

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/leads")
def create_lead(lead: LeadCreate, db: Session = Depends(get_db)):

    existing_lead = db.query(Lead).filter(
        Lead.email == lead.email
    ).first()

    if existing_lead:
        raise HTTPException(
            status_code=400,
            detail="Lead already exists"
        )

    new_lead = Lead(
        name=lead.name,
        email=lead.email,
        phone=lead.phone
    )

    db.add(new_lead)
    db.commit()
    db.refresh(new_lead)

    lead_data = {
        "name": new_lead.name,
        "email": new_lead.email,
        "phone": new_lead.phone
    }

    # Async Slack notification via Celery
    try:
        process_notifications.delay(lead_data)
        logger.info(f"Celery notification task queued for lead: {new_lead.email}")
    except Exception as e:
        logger.error(f"Failed to queue Celery notification: {e}")

    # WhatsApp notification
    try:
        send_whatsapp_message(lead_data)
    except Exception as e:
        logger.error(f"WhatsApp notification failed: {e}")

    return {
        "message": "Lead created successfully",
        "lead_id": new_lead.id
    }
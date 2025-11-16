from typing import List, Dict, Any
from app.models.email import Email
from app.core.database import SessionLocal
from app.workers.email_worker import process_email, analyze_email_content

def save_email_to_db(email_data: Dict[str, Any]) -> Email:
    """
    Save an email to the database
    """
    db = SessionLocal()
    try:
        email = Email(**email_data)
        db.add(email)
        db.commit()
        db.refresh(email)
        return email
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

def process_incoming_email(email_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Process an incoming email:
    1. Save to database
    2. Queue for background processing
    """
    # Save email to database
    email = save_email_to_db(email_data)
    
    # Queue for background processing
    process_email.delay(email_data)
    analyze_email_content.delay(email_data.get("body", ""))
    
    return {"status": "queued", "email_id": email.id}

def get_user_emails(user_id: int, limit: int = 50) -> List[Email]:
    """
    Get emails for a specific user
    """
    db = SessionLocal()
    try:
        emails = db.query(Email).filter(Email.user_id == user_id).limit(limit).all()
        return emails
    finally:
        db.close()
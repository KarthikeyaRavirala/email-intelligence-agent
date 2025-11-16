from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.email import Email
from app.services.email_service import get_user_emails

router = APIRouter()

@router.get("/emails/{user_id}", response_model=List[Email])
async def get_emails(user_id: int, limit: int = 50):
    """
    Get emails for a specific user
    """
    try:
        emails = get_user_emails(user_id, limit)
        return emails
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve emails: {str(e)}"
        )

@router.post("/emails/process")
async def process_email_endpoint(email_data: dict):
    """
    Process an incoming email
    """
    try:
        # In a real implementation, this would process the email
        return {"message": "Email processing initiated"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process email: {str(e)}"
        )
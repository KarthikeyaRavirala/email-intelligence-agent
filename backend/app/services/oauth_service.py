from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
import os

# Scopes required for accessing Gmail
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def get_gmail_oauth_flow():
    """
    Create and return a Google OAuth flow for Gmail authentication
    """
    # In production, you would load this from a secure configuration
    client_config = {
        "web": {
            "client_id": os.getenv("GOOGLE_CLIENT_ID"),
            "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
        }
    }
    
    flow = Flow.from_client_config(
        client_config, scopes=SCOPES
    )
    
    return flow

def refresh_credentials(credentials):
    """
    Refresh expired credentials
    """
    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())
    return credentials
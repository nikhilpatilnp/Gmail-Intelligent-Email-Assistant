
"""
Gmail Intelligent Email Assistant
Module: Gmail OAuth 2.0 Authentication

Purpose:
- Authenticate the user with Google.
- Obtain read-only Gmail access.
- Save and reuse the OAuth token.
- Create an authenticated Gmail API service.
"""

from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

# Locate the main project directory.
BASE_DIR = Path(__file__).resolve().parents[2]

# Google OAuth client credentials.
CREDENTIALS_FILE = BASE_DIR / "credentials.json"

# Generated after successful authentication.
TOKEN_FILE = BASE_DIR / "token.json"


# --------------------------------------------------
# 2. Gmail permissions
# --------------------------------------------------

# Read-only permission.
# The application cannot send, delete or modify emails.
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]


# --------------------------------------------------
# 3. Authenticate with Google
# --------------------------------------------------

def authenticate_gmail():
    """
    Authenticate the user using Google OAuth 2.0.

    Returns:
        Credentials: Valid Google OAuth credentials.
    """

    credentials = None

    # Check whether a previous authentication token exists.
    if TOKEN_FILE.exists():

        credentials = Credentials.from_authorized_user_file(
            str(TOKEN_FILE),
            SCOPES
        )

    # Refresh an expired token when possible.
    if credentials and credentials.expired and credentials.refresh_token:

        credentials.refresh(Request())

    # Start OAuth login if no valid credentials exist.
    if not credentials or not credentials.valid:

        if not CREDENTIALS_FILE.exists():
            raise FileNotFoundError(
                f"Google credentials file not found: {CREDENTIALS_FILE}"
            )

        flow = InstalledAppFlow.from_client_secrets_file(
            str(CREDENTIALS_FILE),
            SCOPES
        )

        credentials = flow.run_local_server(
            port=0,
            access_type="offline",
            prompt="consent"
        )

        # Save the authentication token locally.
        TOKEN_FILE.write_text(credentials.to_json())

    return credentials


# --------------------------------------------------
# 4. Create Gmail API service
# --------------------------------------------------

def get_gmail_service():
    """
    Create and return an authenticated Gmail API service.
    """

    credentials = authenticate_gmail()

    service = build(
        "gmail",
        "v1",
        credentials=credentials
    )

    return service

def get_gmail_profile():
    """
    Retrieve the authenticated user's Gmail profile.
    """

    service = get_gmail_service()

    profile = service.users().getProfile(
        userId="me"
    ).execute()

    return profile

# --------------------------------------------------
# 5. Run module directly for authentication testing
# --------------------------------------------------

if __name__ == "__main__":

    try:
        profile = get_gmail_profile()

        print("\nGmail API connection successful!")
        print("Email address:", profile.get("emailAddress"))
        print("Total messages:", profile.get("messagesTotal"))
        print("Total threads:", profile.get("threadsTotal"))

    except Exception as error:
        print("Gmail API connection failed.")
        print(f"Error: {error}")

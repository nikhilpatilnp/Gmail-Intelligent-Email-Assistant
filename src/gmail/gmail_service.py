
"""
Gmail Intelligent Email Assistant
Module: Gmail Service

Purpose:
- Retrieve recent emails from Gmail.
- Extract basic email information.
- Keep Gmail API operations separate from authentication.
"""

from src.auth.gmail_auth import get_gmail_service


# --------------------------------------------------
# 1. Retrieve recent email IDs
# --------------------------------------------------

def get_recent_emails(max_results=10):
    """
    Retrieve recent emails from Gmail.

    Args:
        max_results (int): Maximum number of emails to retrieve.

    Returns:
        list: List containing basic email information.
    """

    service = get_gmail_service()

    # Request recent messages from Gmail.
    response = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = response.get("messages", [])

    email_list = []

    # Retrieve details for each email.
    for message in messages:

        email_details = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=[
                "From",
                "To",
                "Subject",
                "Date"
            ]
        ).execute()

        headers = email_details.get("payload", {}).get(
            "headers", []
        )

        # Convert headers into a dictionary.
        header_data = {
            header["name"].lower(): header["value"]
            for header in headers
        }

        email = {
            "id": message["id"],
            "thread_id": message["threadId"],
            "sender": header_data.get("from", "Unknown"),
            "recipient": header_data.get("to", "Unknown"),
            "subject": header_data.get("subject", "No Subject"),
            "date": header_data.get("date", "Unknown"),
            "snippet": email_details.get("snippet", "")
        }

        email_list.append(email)

    return email_list


# --------------------------------------------------
# 3. Retrieve unread emails
# --------------------------------------------------

def get_unread_emails(max_results=10):
    """
    Retrieve unread emails from Gmail.

    Args:
        max_results (int): Maximum number of unread emails.

    Returns:
        list: Unread email information.
    """

    service = get_gmail_service()

    # Search Gmail for unread messages.
    response = service.users().messages().list(
        userId="me",
        q="is:unread",
        maxResults=max_results
    ).execute()

    messages = response.get("messages", [])

    unread_emails = []

    for message in messages:

        email_details = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=[
                "From",
                "To",
                "Subject",
                "Date"
            ]
        ).execute()

        headers = email_details.get(
            "payload", {}
        ).get("headers", [])

        header_data = {
            header["name"].lower(): header["value"]
            for header in headers
        }

        email = {
            "id": message["id"],
            "thread_id": message["threadId"],
            "sender": header_data.get("from", "Unknown"),
            "recipient": header_data.get("to", "Unknown"),
            "subject": header_data.get("subject", "No Subject"),
            "date": header_data.get("date", "Unknown"),
            "snippet": email_details.get("snippet", "")
        }

        unread_emails.append(email)

    return unread_emails


# --------------------------------------------------
# 4. Retrieve important emails
# --------------------------------------------------

def get_important_emails(max_results=10):
    """
    Retrieve emails marked as important by Gmail.

    Args:
        max_results (int): Maximum number of emails.

    Returns:
        list: Important email information.
    """

    service = get_gmail_service()

    response = service.users().messages().list(
        userId="me",
        q="is:important",
        maxResults=max_results
    ).execute()

    messages = response.get("messages", [])

    important_emails = []

    for message in messages:

        email_details = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=[
                "From",
                "To",
                "Subject",
                "Date"
            ]
        ).execute()

        headers = email_details.get(
            "payload", {}
        ).get("headers", [])

        header_data = {
            header["name"].lower(): header["value"]
            for header in headers
        }

        email = {
            "id": message["id"],
            "thread_id": message["threadId"],
            "sender": header_data.get("from", "Unknown"),
            "recipient": header_data.get("to", "Unknown"),
            "subject": header_data.get("subject", "No Subject"),
            "date": header_data.get("date", "Unknown"),
            "snippet": email_details.get("snippet", "")
        }

        important_emails.append(email)

    return important_emails


# --------------------------------------------------
# 5. Search emails using Gmail search queries
# --------------------------------------------------

def search_emails(query, max_results=10):
    """
    Search emails using Gmail search operators.

    Args:
        query (str): Gmail search query.
        max_results (int): Maximum number of emails to retrieve.

    Returns:
        list: Matching email information.

    Examples:
        from:example@gmail.com
        subject:interview
        is:unread
        has:attachment
        after:2026/12/01
    """

    service = get_gmail_service()

    # Search Gmail using the provided query.
    response = service.users().messages().list(
        userId="me",
        q=query,
        maxResults=max_results
    ).execute()

    messages = response.get("messages", [])

    search_results = []

    # Retrieve metadata for each matching email.
    for message in messages:

        email_details = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=[
                "From",
                "To",
                "Subject",
                "Date"
            ]
        ).execute()

        headers = email_details.get(
            "payload", {}
        ).get("headers", [])

        # Convert email headers into a dictionary.
        header_data = {
            header["name"].lower(): header["value"]
            for header in headers
        }

        email = {
            "id": message["id"],
            "thread_id": message["threadId"],
            "sender": header_data.get("from", "Unknown"),
            "recipient": header_data.get("to", "Unknown"),
            "subject": header_data.get("subject", "No Subject"),
            "date": header_data.get("date", "Unknown"),
            "snippet": email_details.get("snippet", "")
        }

        search_results.append(email)

    return search_results



# --------------------------------------------------
# 5. Test Gmail important email retrieval
# --------------------------------------------------
def get_email_details(email_id):

    service = get_gmail_service()

    email_details = service.users().messages().get(
        userId="me",
        id=email_id,
        format="full"
    ).execute()

    payload = email_details.get("payload", {})

    headers = payload.get("headers", [])

    header_data = {
        header["name"].lower(): header["value"]
        for header in headers
    }

    email = {
        "id": email_details["id"],
        "thread_id": email_details["threadId"],
        "sender": header_data.get("from", "Unknown"),
        "recipient": header_data.get("to", "Unknown"),
        "subject": header_data.get("subject", "No Subject"),
        "date": header_data.get("date", "Unknown"),
        "snippet": email_details.get("snippet", ""),
        "body": ""
    }

    def extract_body(payload):

        body = ""

        if "data" in payload.get("body", {}):
            body_data = payload["body"]["data"]

            import base64

            decoded_data = base64.urlsafe_b64decode(
                body_data + "=" * (-len(body_data) % 4)
            )

            body = decoded_data.decode("utf-8", errors="replace")

        for part in payload.get("parts", []):
            body += extract_body(part)

        return body

    email["body"] = extract_body(payload)

    return email
# --------------------------------------------------
# 6. Test Gmail search functionality
# --------------------------------------------------
def get_today_emails(max_results=10):

    from datetime import datetime

    today = datetime.now().strftime("%Y/%m/%d")

    tomorrow = datetime.now().date()
    from datetime import timedelta
    tomorrow = (tomorrow + timedelta(days=1)).strftime("%Y/%m/%d")

    query = f"after:{today} before:{tomorrow}"

    return search_emails(query=query, max_results=max_results)
# --------------------------------------------------
# 7. Test full email details
# --------------------------------------------------
# --------------------------------------------------
# 8. Test today's emails
# --------------------------------------------------

if __name__ == "__main__":

    try:

        print("\nToday's Emails")
        print("=" * 60)

        emails = get_today_emails(max_results=10)

        for index, email in enumerate(emails, start=1):

            print(f"\nEmail {index}")
            print("-" * 40)
            print("From:", email["sender"])
            print("Subject:", email["subject"])
            print("Date:", email["date"])
            print("Snippet:", email["snippet"])

        print("\n" + "=" * 60)
        print("Total emails received today:", len(emails))

    except Exception as error:

        print("\nFailed to retrieve today's emails.")
        print("Error:", error)
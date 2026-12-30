
"""
Gmail Intelligent Email Assistant
Database Tools

These tools expose existing SQLite database
functions to our AI agent.
"""

from langchain_core.tools import tool

from src.database.database import (
    get_email_analysis as db_get_email_analysis,
    get_all_email_analyses as db_get_all_email_analyses
)


@tool
def get_saved_email_analysis(email_id: str) -> dict:
    """
    Retrieve previously saved AI analysis for a specific email.

    Args:
        email_id: Gmail ID of the email.

    Returns:
        Previously saved email analysis.
    """

    result = db_get_email_analysis(email_id)

    if result is None:
        return {
            "message": "No saved analysis found for this email."
        }

    return result


@tool
def get_all_saved_analyses() -> list:
    """
    Retrieve all previously saved email analyses from SQLite.

    Returns:
        List of saved email analysis records.
    """

    return db_get_all_email_analyses()


@tool
def get_high_importance_emails() -> list:
    """
    Retrieve saved emails marked as High importance.

    Returns:
        List of high-importance email analysis records.
    """

    analyses = db_get_all_email_analyses()

    return [
        email for email in analyses
        if email.get("importance", "").lower() == "high"
    ]


@tool
def get_emails_requiring_reply() -> list:
    """
    Retrieve saved emails that require a reply.

    Returns:
        List of email analysis records requiring a reply.
    """

    analyses = db_get_all_email_analyses()

    return [
        email for email in analyses
        if email.get("requires_reply") is True
    ]


# Collection of database tools available to our agent
database_tools = [
    get_saved_email_analysis,
    get_all_saved_analyses,
    get_high_importance_emails,
    get_emails_requiring_reply
]

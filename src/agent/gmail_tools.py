
"""
Gmail Intelligent Email Assistant
Gmail Tools

These tools expose existing Gmail API functions
so that our AI agent can invoke them.
"""

from langchain_core.tools import tool

from src.gmail.gmail_service import (
    get_recent_emails as gmail_get_recent_emails,
    get_unread_emails as gmail_get_unread_emails,
    get_important_emails as gmail_get_important_emails,
    get_today_emails as gmail_get_today_emails,
    search_emails as gmail_search_emails
)


@tool
def get_recent_emails(max_results: int = 10) -> list:
    """
    Retrieve the most recent emails from Gmail.

    Args:
        max_results: Maximum number of emails to retrieve.

    Returns:
        List of recent email details.
    """

    return gmail_get_recent_emails(max_results=max_results)


@tool
def get_unread_emails(max_results: int = 10) -> list:
    """
    Retrieve unread emails from Gmail.

    Args:
        max_results: Maximum number of unread emails to retrieve.

    Returns:
        List of unread email details.
    """

    return gmail_get_unread_emails(max_results=max_results)


@tool
def get_important_emails(max_results: int = 10) -> list:
    """
    Retrieve important emails from Gmail.

    Args:
        max_results: Maximum number of important emails to retrieve.

    Returns:
        List of important email details.
    """

    return gmail_get_important_emails(max_results=max_results)


@tool
def get_today_emails(max_results: int = 10) -> list:
    """
    Retrieve emails received today.

    Args:
        max_results: Maximum number of emails to retrieve.

    Returns:
        List of today's emails.
    """

    return gmail_get_today_emails(max_results=max_results)


@tool
def search_emails(query: str, max_results: int = 10) -> list:
    """
    Search Gmail using a Gmail search query.

    Args:
        query: Gmail search query, such as from:example@gmail.com.
        max_results: Maximum number of emails to retrieve.

    Returns:
        List of matching emails.
    """

    return gmail_search_emails(
        query=query,
        max_results=max_results
    )


# Collection of tools available to our agent
gmail_tools = [
    get_recent_emails,
    get_unread_emails,
    get_important_emails,
    get_today_emails,
    search_emails
]

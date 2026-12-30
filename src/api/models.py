
"""
Gmail Intelligent Email Assistant
Pydantic Request and Response Models

Purpose:
    Validate incoming user requests.
    Define structured API responses.
"""

from pydantic import BaseModel, Field


class AgentRequest(BaseModel):
    """
    Request model for the Gmail AI assistant.

    Example:
    {
        "query": "Show me my unread emails."
    }
    """

    query: str = Field(
        ...,
        min_length=1,
        description="User's question for the Gmail AI assistant"
    )


class AgentResponse(BaseModel):
    """
    Response model returned by the AI agent.
    """

    response: str
    status: str = "success"

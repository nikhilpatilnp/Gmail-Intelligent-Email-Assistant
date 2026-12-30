
"""
Gmail Intelligent Email Assistant
FastAPI Backend

Purpose:
    Provide API endpoints for the Gmail AI agent.

Endpoints:
    GET  /       - Welcome message
    GET  /health - API health check
    POST /ask    - Execute the LangGraph agent
"""

from fastapi import FastAPI, HTTPException

from src.api.models import AgentRequest, AgentResponse
from src.agent.agent_graph import run_agent


# --------------------------------------------------
# 1. CREATE FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="Gmail Intelligent Email Assistant",
    description="API backend for our local AI-powered Gmail assistant",
    version="1.0.0"
)


# --------------------------------------------------
# 2. HOME ENDPOINT
# --------------------------------------------------

@app.get("/")
def home():
    """
    Basic welcome endpoint.
    """

    return {
        "message": "Gmail Intelligent Email Assistant API is running!",
        "status": "success"
    }


# --------------------------------------------------
# 3. HEALTH CHECK ENDPOINT
# --------------------------------------------------

@app.get("/health")
def health_check():
    """
    Check whether the FastAPI application is responding.

    This endpoint does not execute the AI agent.
    """

    return {
        "status": "healthy",
        "application": "Gmail Intelligent Email Assistant",
        "backend": "FastAPI"
    }


# --------------------------------------------------
# 4. AI AGENT ENDPOINT
# --------------------------------------------------

@app.post("/ask", response_model=AgentResponse)
def ask_agent(request: AgentRequest):
    """
    Receive a user question and execute the LangGraph agent.

    Workflow:
        1. Receive user query.
        2. Validate request through Pydantic.
        3. Execute LangGraph agent.
        4. Extract final assistant response.
        5. Return structured JSON response.
    """

    try:

        # Execute the existing LangGraph agent
        result = run_agent(request.query)

        # Extract the final assistant message
        final_message = result["messages"][-1]

        # Check whether the assistant generated a response
        if not final_message.content:

            raise HTTPException(
                status_code=500,
                detail="The AI agent returned an empty response."
            )

        # Return structured API response
        return AgentResponse(
            response=final_message.content,
            status="success"
        )

    except HTTPException:
        raise

    except Exception as error:

        # Log the actual error locally for debugging
        print("Agent execution error:", str(error))

        # Return a safe error message to the API user
        raise HTTPException(
            status_code=500,
            detail="The AI agent could not process your request."
        )

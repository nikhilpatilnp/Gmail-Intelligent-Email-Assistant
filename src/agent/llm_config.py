
"""
Gmail Intelligent Email Assistant
LLM Configuration

Connects our local Ollama model with
the Gmail and database tools.
"""

from langchain_ollama import ChatOllama

from src.agent.gmail_tools import gmail_tools
from src.agent.database_tools import database_tools


# Local Ollama configuration
MODEL_NAME = "llama3.2:3b"
OLLAMA_BASE_URL = "http://localhost:11434"


# Initialize the local language model
llm = ChatOllama(
    model=MODEL_NAME,
    base_url=OLLAMA_BASE_URL,
    temperature=0
)


# Combine Gmail and database tools
available_tools = gmail_tools + database_tools


# Make all tools available to the LLM
llm_with_tools = llm.bind_tools(available_tools)


def get_llm():
    """
    Return the configured Ollama model.
    """

    return llm


def get_llm_with_tools():
    """
    Return the Ollama model connected with all tools.
    """

    return llm_with_tools


# Display configuration when running this file directly
if __name__ == "__main__":

    print("\nGmail Intelligent Email Assistant")
    print("=" * 50)

    print("LLM Model:", MODEL_NAME)
    print("Ollama URL:", OLLAMA_BASE_URL)

    print("Total Gmail Tools:", len(gmail_tools))
    print("Total Database Tools:", len(database_tools))
    print("Total Available Tools:", len(available_tools))

    print("\nLLM successfully configured with tools!")

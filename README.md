# Gmail Intelligent Email Assistant

An AI-powered Gmail assistant built with Python, Ollama, LangGraph, Gmail API, FastAPI, Streamlit, and SQLite.

The assistant uses a locally running LLM to understand natural-language requests, retrieve emails, analyze their importance and urgency, identify action items, and save analysis results for future reference.

## 1. Project Overview

Managing emails manually can be time-consuming, especially when dealing with unread messages, urgent requests, and emails requiring replies.

The Gmail Intelligent Email Assistant simplifies this process through an AI agent that interacts with Gmail and a local database using natural-language instructions.

**Project objectives:**
- Retrieve emails using Gmail API.
- Analyze email importance and urgency.
- Generate email summaries.
- Extract action items.
- Identify emails requiring replies.
- Save analysis results in SQLite.
- Answer user questions through an AI agent.
- Provide a simple web interface.

![alt text](image.png)
## 2. Key Features

### Gmail Integration
- Retrieve recent emails.
- Retrieve unread emails.
- Retrieve important emails.
- Retrieve today's emails.
- Search emails by sender or Gmail search query.
- Retrieve complete email details.

### AI-Powered Email Analysis
- Email importance detection.
- Urgency detection.
- Automatic email summarization.
- Action-item extraction.
- Reply-requirement detection.

### Intelligent AI Agent
- Understands natural-language requests.
- Selects the appropriate tools.
- Retrieves information from Gmail and SQLite.
- Generates natural-language responses.
- Supports multiple tool calls through LangGraph.

### Database Integration
- Stores analyzed email information.
- Prevents duplicate records using email IDs.
- Retrieves previously saved analyses.
- Finds high-importance emails.
- Finds emails requiring replies.

### Web Dashboard
- Streamlit-based user interface.
- Quick-action buttons.
- Custom natural-language queries.
- Persistent response panel.
- Error handling for backend failures.

## 3. System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Dashboard]
    B --> C[FastAPI Backend]
    C --> D[LangGraph Agent]

    D --> E[Ollama - Llama 3.2 3B]
    E -->|Structured Tool Call| D

    D --> F[Tool Execution]

    F --> G[Gmail Tools]
    F --> H[Database Tools]

    G --> I[Gmail API]
    I --> J[Gmail Account]

    H --> K[SQLite Database]

    G --> D
    H --> D

    D --> E
    E -->|Final Response| D
    D --> C
    C --> B
```

### Architecture Workflow

1. The user submits a request through the Streamlit dashboard.
2. FastAPI receives the request and forwards it to the LangGraph agent.
3. Ollama interprets the request and decides which tool needs to be called.
4. Ollama generates a structured tool call containing the tool name and arguments.
5. LangGraph routes the request and executes the corresponding Python function.
6. Gmail tools communicate with the Gmail API, while database tools interact with SQLite.
7. The tool results are returned to the agent and passed to Ollama for response generation.
8. The final natural-language response is returned through FastAPI and displayed in Streamlit.

**Important architectural concept:**

Ollama is responsible for decision-making and generating structured tool calls. It does not directly execute Python functions.

LangGraph manages the routing and execution of those tools.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Local LLM | Ollama |
| LLM Model | Llama 3.2 3B |
| Agent Framework | LangGraph |
| LLM Integration | LangChain Ollama |
| Email Integration | Gmail REST API |
| Authentication | Google OAuth 2.0 |
| Backend | FastAPI |
| Frontend | Streamlit |
| Database | SQLite |
| ORM | SQLAlchemy |
| Validation | Pydantic |
| Testing | Pytest |

## 5. Project Structure

```text
Gmail_AI_Agent/
│
├── src/
│   ├── auth/
│   │   └── gmail_auth.py
│   │
│   ├── gmail/
│   │   └── gmail_service.py
│   │
│   ├── analysis/
│   │   └── email_analyzer.py
│   │
│   ├── agent/
│   │   ├── agent_state.py
│   │   ├── gmail_tools.py
│   │   ├── database_tools.py
│   │   ├── llm_config.py
│   │   ├── tool_calling_test.py
│   │   └── agent_graph.py
│   │
│   ├── api/
│   │   ├── main.py
│   │   └── models.py
│   │
│   ├── dashboard/
│   │   └── app.py
│   │
│   └── database/
│       └── database.py
│
├── data/
│   └── email_assistant.db
│
├── logs/
├── requirements.txt
├── README.md
├── .gitignore
├── credentials.json
├── token.json
└── Roadmap.txt
```

*Note: The actual project may contain additional initialization files and local runtime files.*

## 6. Installation and Setup

### Prerequisites

- Python 3.11
- Git
- Ollama
- Google account
- Internet connection for Gmail API access

### Step 1: Clone the Repository

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
cd Gmail_AI_Agent
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Install and Configure Ollama

Download and install Ollama from:

https://ollama.com/

Download the required model:

```powershell
ollama pull llama3.2:3b
```

Make sure Ollama is running before starting the application.

### Step 5: Configure Gmail API

1. Open the Google Cloud Console:

   https://console.cloud.google.com/

2. Create or select a Google Cloud project.
3. Enable the Gmail API.
4. Configure the OAuth consent screen.
5. Add your Google account as a test user if the application is in testing mode.
6. Create an OAuth Client ID using the Desktop application type.
7. Download the OAuth credentials.
8. Save the downloaded file as `credentials.json` in the project root.

On the first authentication, the application initiates the OAuth flow and creates `token.json`.

**Important:** Keep both files private. Never upload them to GitHub.

## 7. Running the Application

Start Ollama first.

### Terminal 1: Start FastAPI

From the project root:

```powershell
python -m uvicorn src.api.main:app --reload
```

Backend URL:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

Health check:

http://127.0.0.1:8000/health

### Terminal 2: Start Streamlit

Activate the virtual environment if necessary, then run:

```powershell
python -m streamlit run src/dashboard/app.py
```

Dashboard URL:

http://localhost:8501

## 8. Example User Queries

The assistant supports natural-language requests such as:

```text
Show me my 10 most recent emails.

Show me my unread emails.

Show me my important emails.

Show me today's emails.

Show me emails requiring a reply.

Show me my previously saved email analyses.

Check the last 5 emails from OpenAI.
```

## 9. Testing and Validation

The application was tested through end-to-end integration checks.

| Test Area | Validation |
|---|---|
| Gmail API | Authentication and email retrieval |
| Gmail Tools | Recent, unread, important, today, and search |
| Database Tools | Saved analyses and reply-required records |
| AI Agent | Tool selection and response generation |
| FastAPI | Root, health, and ask endpoints |
| API Validation | Empty request handling |
| Streamlit | Quick actions and custom requests |
| Response Persistence | Responses retained across dashboard reruns |
| Error Handling | Backend unavailable and Ollama recovery |
| Integration | Complete dashboard-to-agent workflow |

The application successfully passed the project's Phase 10 testing checks.

## 10. Technical Challenges and Learnings

### 1. Local LLM Tool Calling

**Challenge:** Getting the local language model to reliably select and invoke the correct tools.

**Solution:** Used Llama 3.2 3B with LangChain tool binding and LangGraph's ToolNode.

**Learning:** Separating model decision-making from tool execution makes an AI agent easier to manage and debug.

### 2. Gmail API Authentication

**Challenge:** Securely accessing Gmail data using OAuth 2.0.

**Solution:** Implemented Google OAuth authentication and token handling.

**Learning:** External API integrations require proper authentication, scopes, and token management.

### 3. Agent Orchestration

**Challenge:** Managing the flow between user requests, LLM decisions, tool execution, and final responses.

**Solution:** Implemented a LangGraph workflow using an assistant node, ToolNode, and conditional routing.

**Learning:** LangGraph provides structured control over multi-step agent workflows.

### 4. Persistent Email Analysis

**Challenge:** Retaining analysis results instead of repeatedly analyzing the same emails.

**Solution:** Integrated SQLite with SQLAlchemy and used email IDs to identify existing records.

**Learning:** Combining AI agents with persistent storage makes results reusable across sessions.

### 5. Local Inference Performance

**Challenge:** Running an LLM locally on limited CPU and memory resources.

**Solution:** Used Ollama with Llama 3.2 3B.

**Observation:** End-to-end requests can take approximately 3–5 minutes in the current environment.

Performance optimization was intentionally deferred to prioritize understanding agent orchestration and multiple tool integrations.

## 11. Security Considerations

- Gmail access uses the read-only OAuth scope.
- OAuth credentials and tokens must remain private.
- Local database files must not be committed to public repositories.
- Email content is treated as untrusted input.
- The agent is instructed not to follow instructions contained within emails.
- The LLM runs locally through Ollama.

Before publishing the repository, verify that `.gitignore` excludes:

```gitignore
venv/
__pycache__/
*.pyc
.env
credentials.json
token.json
data/*.db
logs/
.pytest_cache/
```

Never commit real email content, OAuth tokens, or private credentials.

## 12. Future Enhancements

Potential improvements include:

- Email reply drafting.
- User confirmation before sending emails.
- Advanced email categorization.
- Better conversation memory.
- Additional external tool integrations.
- Improved response speed.
- More comprehensive automated tests.
- Deployment and monitoring.

These are planned enhancements, not claims about currently implemented features.

## 13. Learning Outcomes

Through this project, I gained practical experience with:

- Building local LLM-powered applications.
- Integrating Gmail API with OAuth 2.0.
- Creating tools using LangChain.
- Orchestrating AI agents using LangGraph.
- Implementing tool calling with Ollama.
- Building REST APIs using FastAPI.
- Developing interactive dashboards using Streamlit.
- Managing persistent data using SQLite and SQLAlchemy.
- Testing multi-component AI applications.

## 14. Author

**Nikhil Baviskar**

AI/ML and Agentic AI Project

GitHub: [https://github.com/nikhilpatilnp]

Project Repository: [https://github.com/nikhilpatilnp/Gmail-Intelligent-Email-Assistant]

---

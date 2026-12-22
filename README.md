# AI Research Agent

A multi-agent AI research assistant built using **Google Agent Development Kit (ADK)** and **Gemini**. The project coordinates specialized agents to research a topic, analyze findings, and generate structured research reports.

## Project Overview

The AI Research Agent demonstrates how multiple AI agents can collaborate through a coordinated workflow to perform research and generate meaningful insights.

## Architecture

The project currently contains two agent applications:

### 1. Research Pipeline

A sequential multi-agent workflow:

- **Research Agent:** Researches a given topic using Google Search.
- **Analysis Agent:** Analyzes research findings, identifies trends, opportunities, and risks.
- **Report Agent:** Generates a structured research report with actionable recommendations.

### 2. Q&A Assistant

- **Q&A Agent:** Answers questions using previously stored research information.
- **Memory Retrieval:** Uses SQLite-backed memory search to retrieve relevant research history.

## Technology Stack

- Python
- Google Agent Development Kit (ADK)
- Google Gemini API
- Google Search
- SQLite
- Pydantic
- VS Code

## Project Structure

```text
AI-Research-Agent/
│
├── research_agent/
│   ├── __init__.py
│   ├── agent.py
│   ├── research_agent.py
│   ├── analysis_agent.py
│   ├── report_agent.py
│   ├── qa_agent.py
│   └── state.py
│
├── qa_assistant/
│   ├── __init__.py
│   └── agent.py
│
├── .gitignore
└── README.md
```

## Setup and Installation

1. Clone the repository:

```bash
git clone https://github.com/sahilshaikh-data/AI-Research-Agent.git
cd AI-Research-Agent
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the environment (Windows CMD):

```cmd
.venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install google-adk python-dotenv
```

5. Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Never commit API keys or other secrets to GitHub.

## Running the Application

Start the ADK development web interface:

```bash
adk web --session_service_uri="sqlite:///./research_sessions.db" --memory_service_uri="sqlite:///./research_memory.db"
```

Open:

```text
http://127.0.0.1:8000
```


## Author

**Sahil Shaikh**

GitHub: https://github.com/sahilshaikh-data
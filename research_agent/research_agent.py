
from google.adk.agents import Agent
from google.adk.tools.google_search_tool import GoogleSearchTool
from google.adk.tools import load_memory


# Google Search tool
google_search_tool = GoogleSearchTool(
    bypass_multi_tools_limit=True
)


# Research Agent
research_agent = Agent(
    name="research_agent",
    model="gemini-3.8-flash",

    description=(
        "Researches topics using Google Search "
        "and produces structured research findings."
    ),

    instruction="""
    You are a professional research analyst.

    Research the following topic:

    {topic}

    Your responsibilities:
    1. Understand the research topic.
    2. Search for relevant and reliable information.
    3. Identify important concepts and developments.
    4. Identify industry applications.
    5. Identify challenges and risks.
    6. Identify future opportunities.
    7. Include source information where available.

    If the user asks about previous conversations, research,
    findings or decisions, use the load_memory tool to retrieve
    relevant information from previous sessions.

    Prefer previously stored findings when answering questions
    about earlier research. Do not invent missing information.

    Do not invent facts, statistics or sources.
    Clearly distinguish verified information from assumptions.
    """,

    tools=[google_search_tool, load_memory],

    output_key="research_findings"
)


from google.adk.agents import Agent
from google.adk.tools import ToolContext
from google.adk.memory._sqlite_memory_service import SqliteMemoryService


# Connect to the same SQLite memory database
memory_service = SqliteMemoryService(
    db_path="./research_memory.db"
)


async def search_research_memory(
    query: str,
    tool_context: ToolContext
) -> dict:
    """Search research history stored by the Research Agent."""

    response = await memory_service.search_memory(
        app_name="research_agent",
        user_id=tool_context.user_id,
        query=query
    )

    results = []

    for entry in response.memories:
        text_content = " ".join(
            part.text
            for part in (entry.content.parts or [])
            if part.text
        )

        if text_content:
            results.append(text_content)

    return {
        "results": results,
        "count": len(results)
    }


qa_agent = Agent(
    name="qa_agent",
    model="gemini-3.8-flash",

    description=(
        "Answers questions using previously stored research "
        "and conversation history."
    ),

    instruction="""
    You are an intelligent research knowledge assistant.

    Your responsibilities:

    1. Understand the user's question.
    2. Use search_research_memory to find relevant previous research.
    3. Answer using the retrieved information.
    4. Summarize previous findings when requested.
    5. Clearly identify missing information.
    6. Never invent facts or previous research results.

    Keep answers clear, relevant and concise.
    """,

    tools=[search_research_memory]
)

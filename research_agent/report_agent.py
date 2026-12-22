
from google.adk.agents import Agent

async def save_session_to_memory(callback_context):
    await callback_context.add_session_to_memory()


report_agent = Agent(
    name="report_agent",
    model="gemini-3.8-flash",

    description="Generates a professional research report using research findings and analysis.",
    after_agent_callback=save_session_to_memory,

    instruction="""
    You are a professional research report writer.

    You will receive two inputs:

    RESEARCH FINDINGS:
    {research_findings}

    ANALYSIS:
    {analysis_result}

    Create a comprehensive research report with these sections:

    1. Executive Summary
    2. Research Overview
    3. Key Findings
    4. Industry Applications
    5. Opportunities
    6. Risks and Challenges
    7. Strategic Recommendations
    8. Conclusion

    Use clear professional language.
    Avoid repeating information unnecessarily.
    Do not invent statistics or unsupported facts.
    """,

    output_key="final_report"
)

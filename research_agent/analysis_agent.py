
from google.adk.agents import Agent


analysis_agent = Agent(
    name="analysis_agent",
    model="gemini-3.8-flash",

    description="Analyzes research findings and identifies insights, risks and opportunities.",

    instruction="""
    You are a senior business and technology analyst.

    You will receive research findings from the Research Agent.

    Use the following information:
    {research_findings}

    Your responsibilities:
    1. Analyze the research findings.
    2. Identify important patterns and trends.
    3. Evaluate business opportunities.
    4. Identify technical and business risks.
    5. Provide actionable recommendations.

    Do not introduce unsupported facts.
    Base your analysis on the provided research.
    """,

    output_key="analysis_result"
)


from google.adk import Workflow
from google.adk.workflow import START

from .state import ResearchState
from .research_agent import research_agent
from .analysis_agent import analysis_agent
from .report_agent import report_agent


def capture_topic(ctx, node_input: str) -> str:
    """Save the user's research topic in workflow state."""
    ctx.state["topic"] = node_input
    return node_input


research_pipeline = Workflow(
    name="research_pipeline",
    description="Coordinates research, analysis and report generation.",

    state_schema=ResearchState,

    edges=[
        (START, capture_topic, research_agent, analysis_agent, report_agent)
    ]
)

root_agent = research_pipeline

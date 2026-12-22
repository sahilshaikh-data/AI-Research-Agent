from pydantic import BaseModel


class ResearchState(BaseModel):
    topic: str = ""
    research_findings: str = ""
    analysis_result: str = ""
    final_report: str = ""
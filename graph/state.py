"""
Graph State Definition
──────────────────────
Defines the shared state schema for the LangGraph workflow.
All agents read from and write to this state.
"""

from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """
    Shared state for the multi-agent workflow.
    
    Fields:
        user_requirements: The original user prompt/requirements.
        blueprint:         The Architect's OOP design (output of Architect).
        code:              The Developer's generated C# code.
        tester_result:     Full output from the QA Engineer.
        tester_verdict:    PASS or FAIL.
        tester_feedback:   Feedback for the Developer (set on FAIL).
        tester_retries:    Number of test iterations completed.
        reviewer_result:   Full output from the Reviewer.
        reviewer_verdict:  APPROVED or NEEDS REFACTOR.
        reviewer_feedback: Feedback for the Developer (set on NEEDS REFACTOR).
        reviewer_retries:  Number of review iterations completed.
        final_code:        The approved final code (set by Reviewer on APPROVED).
        saved_files:       List of file paths saved to output/.
        messages:          Accumulated log messages from all agents.
    """
    user_requirements: str
    blueprint: str
    code: str
    tester_result: str
    tester_verdict: str
    tester_feedback: str
    tester_retries: int
    reviewer_result: str
    reviewer_verdict: str
    reviewer_feedback: str
    reviewer_retries: int
    final_code: str
    saved_files: list[str]
    messages: Annotated[list[str], add_messages]

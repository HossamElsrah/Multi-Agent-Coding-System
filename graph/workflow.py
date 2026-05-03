"""
LangGraph Workflow
──────────────────
Defines the multi-agent workflow with conditional routing.
"""

from langgraph.graph import StateGraph, END

from graph.state import AgentState
from agents.architect import architect_node
from agents.developer import developer_node
from agents.tester import tester_node
from agents.reviewer import reviewer_node
from tools.file_writer import save_code_to_output
from config import MAX_TESTER_RETRIES, MAX_REVIEWER_RETRIES


def file_saver_node(state: dict) -> dict:
    """Save approved code to output/ directory."""
    code_to_save = state.get("final_code", "") or state.get("code", "")
    result = save_code_to_output(code_to_save)
    return {
        "saved_files": result["saved_files"],
        "messages": [
            f"[File Saver] Saved {result['file_count']} file(s) to output/: "
            + ", ".join(result["saved_files"])
        ],
    }


def route_after_tester(state: dict) -> str:
    """Route after Tester: FAIL → Developer (if retries left), else → Reviewer."""
    verdict = state.get("tester_verdict", "PASS")
    retries = state.get("tester_retries", 0)
    if verdict == "FAIL" and retries < MAX_TESTER_RETRIES:
        return "developer"
    return "reviewer"


def route_after_reviewer(state: dict) -> str:
    """Route after Reviewer: NEEDS REFACTOR → Developer (if retries left), else → file_saver."""
    verdict = state.get("reviewer_verdict", "APPROVED")
    retries = state.get("reviewer_retries", 0)
    if verdict == "NEEDS REFACTOR" and retries < MAX_REVIEWER_RETRIES:
        return "developer"
    return "file_saver"


def build_workflow():
    """
    Build the LangGraph workflow:
    architect → developer → tester →(PASS)→ reviewer →(APPROVED)→ file_saver
                   ↑ FAIL ←──┘                  ↑ REFACTOR ←──┘
    """
    graph = StateGraph(AgentState)

    graph.add_node("architect", architect_node)
    graph.add_node("developer", developer_node)
    graph.add_node("tester", tester_node)
    graph.add_node("reviewer", reviewer_node)
    graph.add_node("file_saver", file_saver_node)

    graph.set_entry_point("architect")
    graph.add_edge("architect", "developer")
    graph.add_edge("developer", "tester")

    graph.add_conditional_edges(
        "tester",
        route_after_tester,
        {"developer": "developer", "reviewer": "reviewer"},
    )

    graph.add_conditional_edges(
        "reviewer",
        route_after_reviewer,
        {"developer": "developer", "file_saver": "file_saver"},
    )

    graph.add_edge("file_saver", END)

    return graph.compile()

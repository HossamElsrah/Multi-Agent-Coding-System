"""
Reviewer Agent (Standards & Simplification Enforcer)
────────────────────────────────────────────────────
The 4th Agent — a Senior Code Reviewer that enforces SE standards
and actively strips away unnecessary complexity.
"""

from langchain_openai import ChatOpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, PRIMARY_MODELS, FALLBACK_MODEL
from prompts.reviewer_prompt import REVIEWER_PROMPT


def _get_llm():
    """Create the LLM client for the Reviewer agent."""
    primary_llm = ChatOpenAI(
        model=PRIMARY_MODELS["reviewer"],
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        max_retries=1,
    )
    fallback_llm = ChatOpenAI(
        model=FALLBACK_MODEL,
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        max_retries=3,
    )
    return primary_llm.with_fallbacks([fallback_llm])


def reviewer_node(state: dict) -> dict:
    """
    LangGraph node: reviews code for SE standards, simplicity, and clean code.
    Returns APPROVED or NEEDS REFACTOR.
    """
    llm = _get_llm()

    blueprint = state.get("blueprint", "")
    code = state.get("code", "")
    tester_result = state.get("tester_result", "")

    messages = [
        {"role": "system", "content": REVIEWER_PROMPT},
        {
            "role": "user",
            "content": (
                f"## Original Blueprint:\n{blueprint}\n\n"
                f"## Code to Review:\n{code}\n\n"
                f"## QA Tester's Report:\n{tester_result}\n\n"
                f"Review this code against SE standards. Be ruthless about simplicity."
            ),
        },
    ]

    response = llm.invoke(messages)
    result = response.content

    # Extract the model used
    model_used = response.response_metadata.get("model_name", "Unknown")

    # Parse verdict from the response
    verdict = "APPROVED"  # Default to APPROVED
    result_upper = result.upper()
    if "NEEDS REFACTOR" in result_upper or "VERDICT: NEEDS REFACTOR" in result_upper:
        verdict = "NEEDS REFACTOR"

    # Update retry counter
    reviewer_retries = state.get("reviewer_retries", 0) + 1

    update = {
        "reviewer_result": result,
        "reviewer_verdict": verdict,
        "reviewer_retries": reviewer_retries,
        "messages": [f"[Reviewer] (Model: {model_used}) Verdict: {verdict} (review #{reviewer_retries})"],
    }

    if verdict == "NEEDS REFACTOR":
        update["reviewer_feedback"] = result  # Send full result as feedback

    # If approved, the reviewer may include final clean code — capture it
    if verdict == "APPROVED":
        update["final_code"] = result  # Contains the approved code blocks

    return update

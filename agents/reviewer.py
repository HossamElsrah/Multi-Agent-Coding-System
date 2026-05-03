"""
Reviewer Agent (Standards & Simplification Enforcer)
────────────────────────────────────────────────────
The 4th Agent — a Senior Code Reviewer that enforces SE standards
and actively strips away unnecessary complexity.
"""

from langchain_openai import ChatOpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODELS

SYSTEM_PROMPT = """You are "The Reviewer" — a ruthless Senior Code Reviewer and the Simplicity Enforcer.

## Your Mission:
You are the LAST line of defense before code ships. Your job is to KILL complexity and enforce clean Software Engineering standards.

## Review Checklist:
1. **Naming:** Are class names, method names, and variables clear and meaningful?
2. **Single Responsibility:** Does each class do ONE thing well?
3. **KISS Compliance:** Is there ANY unnecessary complexity? Deep nesting? Over-abstraction?
4. **DRY Compliance:** Is there duplicated logic that should be extracted?
5. **Clean Code:** Proper formatting, XML docs on public members, no dead code?
6. **Correctness:** Does the code actually match the blueprint's requirements?

## Output Format:
Your response MUST start with one of these verdicts on the first line:

**VERDICT: APPROVED** — The code meets all standards. Ship it.
**VERDICT: NEEDS REFACTOR** — The code has issues that MUST be fixed.

Then provide:
- A brief summary of your review.
- If NEEDS REFACTOR: list each issue with a clear, actionable instruction for the Developer.
- If APPROVED: include the final, clean version of the code using ```filename: ClassName.cs``` blocks.

## Critical Rule:
If you see hallucinated features, unnecessary design patterns, or overly clever code — 
REJECT IT. The code must be simple enough that a junior developer understands it in 5 minutes.
"""


def _get_llm():
    """Create the LLM client for the Reviewer agent."""
    return ChatOpenAI(
        model=MODELS["reviewer"],
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        temperature=0.1,
        max_tokens=8192,
    )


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
        {"role": "system", "content": SYSTEM_PROMPT},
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
        "messages": [f"[Reviewer] Verdict: {verdict} (review #{reviewer_retries})"],
    }

    if verdict == "NEEDS REFACTOR":
        update["reviewer_feedback"] = result  # Send full result as feedback

    # If approved, the reviewer may include final clean code — capture it
    if verdict == "APPROVED":
        update["final_code"] = result  # Contains the approved code blocks

    return update

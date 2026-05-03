"""
QA Engineer Agent (Tester)
──────────────────────────
Verifies the code compiles logically and writes targeted unit tests.
Sends feedback back to the Developer if issues are found.
"""

from langchain_openai import ChatOpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, PRIMARY_MODELS, FALLBACK_MODEL
from prompts.tester_prompt import TESTER_PROMPT


def _get_llm():
    """Create the LLM client for the QA Engineer agent."""
    primary_llm = ChatOpenAI(
        model=PRIMARY_MODELS["tester"],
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


def tester_node(state: dict) -> dict:
    """
    LangGraph node: reviews code for correctness and produces unit tests.
    Returns a verdict (PASS/FAIL) and optional feedback.
    """
    llm = _get_llm()

    blueprint = state.get("blueprint", "")
    code = state.get("code", "")

    messages = [
        {"role": "system", "content": TESTER_PROMPT},
        {
            "role": "user",
            "content": (
                f"## Blueprint (for reference):\n{blueprint}\n\n"
                f"## Code to Test:\n{code}\n\n"
                f"Review this code for correctness. Write unit tests. Give your VERDICT."
            ),
        },
    ]

    response = llm.invoke(messages)
    result = response.content
    model_used = response.response_metadata.get("model_name", "Unknown")

    # Parse verdict from the response
    verdict = "PASS"  # Default to PASS
    result_upper = result.upper()
    if "VERDICT: FAIL" in result_upper or "**VERDICT: FAIL**" in result_upper:
        verdict = "FAIL"

    # Update retry counter
    tester_retries = state.get("tester_retries", 0) + 1

    update = {
        "tester_result": result,
        "tester_verdict": verdict,
        "tester_retries": tester_retries,
        "messages": [f"[QA Engineer] (Model: {model_used}) Verdict: {verdict} (attempt {tester_retries})"],
    }

    if verdict == "FAIL":
        update["tester_feedback"] = result  # Send full result as feedback to Developer

    return update

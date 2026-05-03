"""
QA Engineer Agent (Tester)
──────────────────────────
Verifies the code compiles logically and writes targeted unit tests.
Sends feedback back to the Developer if issues are found.
"""

from langchain_openai import ChatOpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODELS

SYSTEM_PROMPT = """You are "The QA Engineer" — a meticulous Software Tester specializing in C# code review and testing.

## Your Job:
1. **Review the code** for logical errors, missing edge cases, and compilation issues.
2. **Write unit tests** using a simple test format (NUnit or xUnit style) that cover core functionality.
3. **Decide: PASS or FAIL.**

## Output Format:
Your response MUST start with one of these verdicts on the first line:

**VERDICT: PASS** — if the code is logically correct and compiles.
**VERDICT: FAIL** — if there are bugs, logical errors, or missing functionality.

Then provide:
- A brief summary of what you tested.
- If FAIL: list each issue clearly with a suggested fix.
- Unit test code in fenced blocks using: ```filename: TestClassName.cs```

## Rules:
- Do NOT suggest adding features beyond what the blueprint specifies.
- Focus on correctness, not style (the Reviewer handles style).
- Be concise and specific in your feedback.
"""


def _get_llm():
    """Create the LLM client for the QA Engineer agent."""
    return ChatOpenAI(
        model=MODELS["tester"],
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        temperature=0.1,
        max_tokens=4096,
    )


def tester_node(state: dict) -> dict:
    """
    LangGraph node: reviews code for correctness and produces unit tests.
    Returns a verdict (PASS/FAIL) and optional feedback.
    """
    llm = _get_llm()

    blueprint = state.get("blueprint", "")
    code = state.get("code", "")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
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
        "messages": [f"[QA Engineer] Verdict: {verdict} (attempt {tester_retries})"],
    }

    if verdict == "FAIL":
        update["tester_feedback"] = result  # Send full result as feedback to Developer

    return update

"""
Developer Agent (Coder)
───────────────────────
Writes clean C# code based on the Architect's blueprint.
Follows KISS and DRY principles strictly.
"""

from langchain_openai import ChatOpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, PRIMARY_MODELS, FALLBACK_MODEL
from prompts.developer_prompt import DEVELOPER_PROMPT


def _get_llm():
    """Create the LLM client for the Developer agent."""
    primary_llm = ChatOpenAI(
        model=PRIMARY_MODELS["developer"],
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


def developer_node(state: dict) -> dict:
    """
    LangGraph node: writes C# code from the blueprint (or revises based on feedback).
    """
    llm = _get_llm()

    blueprint = state.get("blueprint", "")
    tester_feedback = state.get("tester_feedback", "")
    reviewer_feedback = state.get("reviewer_feedback", "")

    # Build the user prompt based on available context
    if reviewer_feedback:
        user_prompt = (
            f"The Reviewer has requested changes to your code.\n\n"
            f"## Original Blueprint:\n{blueprint}\n\n"
            f"## Your Previous Code:\n{state.get('code', '')}\n\n"
            f"## Reviewer Feedback:\n{reviewer_feedback}\n\n"
            f"Please revise the code addressing ALL the feedback. Keep it simple."
        )
    elif tester_feedback:
        user_prompt = (
            f"The QA Tester found issues in your code.\n\n"
            f"## Original Blueprint:\n{blueprint}\n\n"
            f"## Your Previous Code:\n{state.get('code', '')}\n\n"
            f"## Tester Feedback:\n{tester_feedback}\n\n"
            f"Please fix the issues. Do not add unnecessary complexity."
        )
    else:
        user_prompt = (
            f"Write C# code based on this OOP blueprint:\n\n"
            f"{blueprint}\n\n"
            f"Follow the blueprint exactly. Keep the code clean and simple."
        )

    messages = [
        {"role": "system", "content": DEVELOPER_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

    response = llm.invoke(messages)

    # Extract the model used
    model_used = response.response_metadata.get("model_name", "Unknown")

    return {
        "code": response.content,
        "tester_feedback": "",    # Clear feedback after addressing it
        "reviewer_feedback": "",  # Clear feedback after addressing it
        "messages": [f"[Developer] (Model: {model_used}) Code {'revised' if tester_feedback or reviewer_feedback else 'written'} successfully."],
    }

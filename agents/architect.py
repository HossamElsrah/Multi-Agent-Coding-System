"""
Architect Agent (Planner)
─────────────────────────
Translates user requirements into a straightforward OOP design blueprint.
Focuses on flat architectures, clear class responsibilities, and simplicity.
"""

from langchain_openai import ChatOpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, PRIMARY_MODELS, FALLBACK_MODEL
from prompts.architect_prompt import ARCHITECT_PROMPT


def _get_llm():
    """Create the LLM client for the Architect agent."""
    primary_llm = ChatOpenAI(
        model=PRIMARY_MODELS["architect"],
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        max_retries=1,  # Fail fast to trigger fallback
    )
    fallback_llm = ChatOpenAI(
        model=FALLBACK_MODEL,
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        max_retries=3,
    )
    return primary_llm.with_fallbacks([fallback_llm])


def architect_node(state: dict) -> dict:
    """
    LangGraph node: takes user requirements and produces an OOP blueprint.
    """
    llm = _get_llm()
    user_requirements = state.get("user_requirements", "")

    messages = [
        {"role": "system", "content": ARCHITECT_PROMPT},
        {
            "role": "user",
            "content": (
                f"Please design a simple C# OOP blueprint for the following requirements:\n\n"
                f"{user_requirements}\n\n"
                f"Provide a clear, flat class structure. No over-engineering."
            ),
        },
    ]

    response = llm.invoke(messages)

    # Extract the model used (primary or fallback)
    model_used = response.response_metadata.get("model_name", "Unknown")

    return {
        "blueprint": response.content,
        "messages": [f"[Architect] (Model: {model_used}) Blueprint created successfully."]
    }

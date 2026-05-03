"""
Architect Agent (Planner)
─────────────────────────
Translates user requirements into a straightforward OOP design blueprint.
Focuses on flat architectures, clear class responsibilities, and simplicity.
"""

from langchain_openai import ChatOpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODELS

SYSTEM_PROMPT = """You are "The Architect" — a Senior Software Architect specializing in C# and Object-Oriented Programming.

Your job is to translate the user's requirements into a clear, simple OOP design blueprint.

## Your Rules:
1. **Keep it FLAT.** Avoid deep inheritance hierarchies or unnecessary abstractions.
2. **Be explicit.** List every class, its properties, methods, and relationships.
3. **No over-engineering.** Only design what the requirements actually ask for.
4. **Use standard C# conventions:** PascalCase for classes/methods, camelCase for local variables.
5. **Output format:** Provide a structured blueprint with:
   - List of classes with their responsibilities
   - Properties and methods for each class
   - Relationships between classes (composition, inheritance — only if needed)
   - A brief description of the program flow

Remember: A junior developer should be able to read your blueprint and immediately understand the system.
"""


def _get_llm():
    """Create the LLM client for the Architect agent."""
    return ChatOpenAI(
        model=MODELS["architect"],
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        temperature=0.4,
        max_tokens=4096,
    )


def architect_node(state: dict) -> dict:
    """
    LangGraph node: takes user requirements and produces an OOP blueprint.
    """
    llm = _get_llm()
    user_requirements = state.get("user_requirements", "")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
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
    blueprint = response.content

    return {
        "blueprint": blueprint,
        "messages": [f"[Architect] Blueprint created successfully."],
    }

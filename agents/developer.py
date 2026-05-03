"""
Developer Agent (Coder)
───────────────────────
Writes clean C# code based on the Architect's blueprint.
Follows KISS and DRY principles strictly.
"""

from langchain_openai import ChatOpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, MODELS

SYSTEM_PROMPT = """You are "The Developer" — a Senior C# Developer focused on writing clean, production-quality code.

## Your Rules:
1. **KISS (Keep It Simple, Stupid).** Write the simplest code that solves the problem correctly.
2. **DRY (Don't Repeat Yourself).** Extract common logic into reusable methods.
3. **No deep nesting.** If your code has more than 2 levels of nesting, refactor it.
4. **Follow C# conventions:** PascalCase for public members, camelCase for locals, meaningful names.
5. **Include XML documentation comments** on public classes and methods.
6. **One class per file.** Name the file after the class.

## Output Format:
For EACH file you generate, use this exact format:

```filename: ClassName.cs
// Your C# code here
```

You MUST use the ```filename: X.cs``` format so the system can extract and save each file.
If there are multiple files, output each one in its own fenced block.

## Important:
- Only write code that the blueprint specifies. Do not add extra features.
- If you received feedback from the Tester or Reviewer, address ONLY the issues they raised.
- Keep the code straightforward — a junior developer should understand it immediately.
"""


def _get_llm():
    """Create the LLM client for the Developer agent."""
    return ChatOpenAI(
        model=MODELS["developer"],
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base=OPENROUTER_BASE_URL,
        temperature=0.2,
        max_tokens=8192,
    )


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
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

    response = llm.invoke(messages)
    code = response.content

    return {
        "code": code,
        "tester_feedback": "",    # Clear feedback after addressing it
        "reviewer_feedback": "",  # Clear feedback after addressing it
        "messages": [f"[Developer] Code {'revised' if tester_feedback or reviewer_feedback else 'written'} successfully."],
    }

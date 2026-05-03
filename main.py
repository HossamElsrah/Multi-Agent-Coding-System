"""
Multi-Agent Software Development Framework — Entry Point
═════════════════════════════════════════════════════════
Run: python main.py
"""

from colorama import Fore, Style, init as colorama_init
from graph.workflow import build_workflow

colorama_init(autoreset=True)

# ──────────────────────────────────────────────
# Agent color map for pretty logging
# ──────────────────────────────────────────────
AGENT_COLORS = {
    "Architect":   Fore.CYAN,
    "Developer":   Fore.GREEN,
    "QA Engineer": Fore.YELLOW,
    "Reviewer":    Fore.MAGENTA,
    "File Saver":  Fore.BLUE,
}


def colorize(msg: str) -> str:
    """Apply color based on the agent tag in the message."""
    for agent, color in AGENT_COLORS.items():
        if agent in msg:
            return f"{color}{msg}{Style.RESET_ALL}"
    return msg


def print_banner():
    """Print a startup banner."""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║   🤖  Multi-Agent Software Development Framework            ║
║   ──────────────────────────────────────────────────         ║
║   Architect → Developer → Tester → Reviewer → Output        ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)


def main():
    """Run the multi-agent workflow."""
    print_banner()

    # Get user requirements
    print(f"{Fore.WHITE}📝 Describe the C# application you want to build:")
    print(f"{Fore.WHITE}   (Type your requirements, then press Enter twice to submit)")
    print()

    lines = []
    while True:
        try:
            line = input()
            if line == "" and lines and lines[-1] == "":
                break
            lines.append(line)
        except EOFError:
            break

    user_requirements = "\n".join(lines).strip()

    if not user_requirements:
        print(f"{Fore.RED}❌ No requirements provided. Exiting.")
        return

    print(f"\n{Fore.WHITE}{'─' * 60}")
    print(f"{Fore.WHITE}🚀 Starting workflow with your requirements...")
    print(f"{Fore.WHITE}{'─' * 60}\n")

    # Build and run the workflow
    workflow = build_workflow()

    initial_state = {
        "user_requirements": user_requirements,
        "blueprint": "",
        "code": "",
        "tester_result": "",
        "tester_verdict": "",
        "tester_feedback": "",
        "tester_retries": 0,
        "reviewer_result": "",
        "reviewer_verdict": "",
        "reviewer_feedback": "",
        "reviewer_retries": 0,
        "final_code": "",
        "saved_files": [],
        "messages": [],
    }

    # Stream events to show progress
    print(f"{Fore.WHITE}⏳ Agents are working...\n")

    for event in workflow.stream(initial_state):
        for node_name, node_output in event.items():
            # اطبع رسالة الحالة
            msgs = node_output.get("messages", [])
            for msg in msgs:
                msg_str = msg if isinstance(msg, str) else str(msg)
                print(f"\n{colorize(msg_str)}")
                print(f"{Fore.WHITE}{'=' * 60}")

            # اطبع الرد الكامل لكل Agent
            if node_name == "architect" and "blueprint" in node_output:
                print(f"{Fore.CYAN}{node_output['blueprint']}{Style.RESET_ALL}\n")
            elif node_name == "developer" and "code" in node_output:
                print(f"{Fore.GREEN}{node_output['code']}{Style.RESET_ALL}\n")
            elif node_name == "tester" and "tester_result" in node_output:
                print(f"{Fore.YELLOW}{node_output['tester_result']}{Style.RESET_ALL}\n")
            elif node_name == "reviewer" and "reviewer_result" in node_output:
                print(f"{Fore.MAGENTA}{node_output['reviewer_result']}{Style.RESET_ALL}\n")
            
            print(f"{Fore.WHITE}{'=' * 60}")

    # Final summary
    print(f"\n{Fore.WHITE}{'─' * 60}")
    print(f"{Fore.GREEN}✅ Workflow complete!")
    print(f"{Fore.WHITE}{'─' * 60}")
    print(f"{Fore.WHITE}📁 Check the 'output/' folder for your generated C# files.")


if __name__ == "__main__":
    main()

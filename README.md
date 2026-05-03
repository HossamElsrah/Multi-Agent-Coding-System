# 🤖 Agentic Workflow: Multi-Agent C# Development Framework

An autonomous, multi-agent AI framework built with **Python**, **LangGraph**, and **LangChain**. This framework automates the software development lifecycle for C# applications using advanced Agentic AI workflows. It leverages multiple specialized AI agents that collaborate to design, write, test, review, and persist robust Enterprise C# code.

## 🌟 Key Features
- **Fully Autonomous Workflow**: Simply provide your requirements, and the agents handle the rest.
- **Enterprise-Grade Architecture**: Prompts are strictly tuned to enforce SOLID principles, Dependency Injection, and Design Patterns.
- **Self-Healing Code**: Built-in feedback loops. If the code fails tests or violates clean architecture, it is automatically routed back to the Developer agent for refactoring.
- **Automated Persistence**: Parses generated agent outputs and automatically saves structured `.cs` files to your local disk.
- **Auto-Routing LLMs**: Configured to use OpenRouter's auto-router (`openrouter/free`) to bypass free-tier rate limits and ensure maximum stability by dynamically selecting the best available model.

## 🧠 The Agent Team
The workflow is structured as a Directed Acyclic Graph (DAG) using LangGraph, consisting of 4 AI Agents and 1 Tool:

1. **🏗️ The Architect**: Translates user requirements into a scalable OOP blueprint.
2. **💻 The Developer**: Writes the actual C# code based on the blueprint, utilizing advanced features (Generics, Interfaces, LINQ).
3. **🧪 The QA Engineer (Tester)**: Reviews the code, writes unit tests, and verifies logic. Returns a `PASS` or `FAIL` verdict.
4. **🔬 The Reviewer**: The gatekeeper for Enterprise Quality. Evaluates the code against SOLID principles and design patterns. Returns `APPROVED` or `NEEDS REFACTOR`.
5. **💾 File Saver (Tool)**: Extracts ````filename: X.cs```` code blocks from the final approved output and saves them locally.

## 🛠️ Technology Stack
- **Orchestration:** [LangGraph](https://python.langchain.com/docs/langgraph) & [LangChain](https://python.langchain.com/)
- **LLM Integration:** `langchain-openai` (compatible with OpenRouter)
- **Language:** Python 3.11+
- **Target Output:** C# (Object-Oriented Programming)

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.11 or higher
- An API Key from [OpenRouter](https://openrouter.ai/) (Free or Paid)

### 2. Installation
Clone the repository and install the dependencies:
```bash
git clone https://github.com/yourusername/Agentic-Workflow.git
cd Agentic-Workflow

# Create a virtual environment (Optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 3. Environment Configuration
Copy the example environment file and add your OpenRouter API Key:
```bash
cp .env.example .env
```
Open `.env` and replace `your_openrouter_api_key_here` with your actual API key.

### 4. Running the Framework
Start the interactive CLI by running:
```bash
python main.py
```
1. You will be prompted: `📝 Describe the C# application you want to build:`
2. Type your requirements (e.g., *"Build an E-Commerce Order Processing System with different payment methods using the Strategy Pattern"*).
3. Press **Enter twice** to submit.
4. Watch the agents collaborate in real-time in your terminal!
5. Once the workflow completes, check the `output/` directory for your ready-to-use C# files.

---

## ⚙️ Configuration & Customization
You can easily tweak the framework to fit your specific needs.

### Changing the LLM Models
By default, the framework uses `openrouter/free` for all agents to prevent rate-limiting on new/free accounts. 
If you have an OpenRouter balance and want to utilize massive models (like Llama 3.3 70B, Qwen Coder, or Gemma), open `config.py` and update the `MODELS` dictionary:

```python
MODELS = {
    "architect": "google/gemma-3-27b-it",
    "developer": "qwen/qwen3-coder",
    "tester":    "nvidia/nemotron-3-super-120b-a12b",
    "reviewer":  "google/gemma-3-27b-it",
}
```

### Modifying Agent Prompts
Want the framework to build Python apps instead of C#? Or want it to use specific libraries? 
All agent instructions are centralized. Simply edit the prompts inside `prompts/` (e.g. `prompts/developer_prompt.py`) to change the behavior of the entire team.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📝 License
This project is open-source and available under the [MIT License](LICENSE).

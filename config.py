"""
Configuration module for the Multi-Agent Software Development Framework.
Centralizes model mappings, API settings, and agent configurations.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ──────────────────────────────────────────────
# API Configuration
# ──────────────────────────────────────────────
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in .env file.")

# ──────────────────────────────────────────────
# Model Mapping
# ──────────────────────────────────────────────
# We use openrouter/free as an auto-router to avoid rate limits on specific models.
# If you have an OpenRouter balance, you can use explicit models like:
#   "architect": "google/gemma-3-27b-it"
#   "developer": "qwen/qwen3-coder"
#   "tester":    "nvidia/nemotron-3-super-120b-a12b"
#   "reviewer":  "google/gemma-3-27b-it"
MODELS = {
    "architect": "openrouter/free",
    "developer": "openrouter/free",
    "tester":    "openrouter/free",
    "reviewer":  "openrouter/free",
}

# ──────────────────────────────────────────────
# Output Settings
# ──────────────────────────────────────────────
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

# ──────────────────────────────────────────────
# Workflow Settings
# ──────────────────────────────────────────────
MAX_TESTER_RETRIES = 3      # Max times the Tester can send code back to Developer
MAX_REVIEWER_RETRIES = 2    # Max times the Reviewer can send code back to Developer

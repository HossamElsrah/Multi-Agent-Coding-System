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
# Model Configuration (with Fallbacks)
# ──────────────────────────────────────────────
# The system tries to use these high-quality free models first.
# If they are rate-limited or offline, it falls back to the generic openrouter/free.
PRIMARY_MODELS = {
    "architect": "meta-llama/llama-3.3-70b-instruct:free",
    "developer": "qwen/qwen2.5-coder-32b-instruct:free",
    "tester":    "google/gemma-3-27b-it:free",
    "reviewer":  "meta-llama/llama-3.3-70b-instruct:free",
}

FALLBACK_MODEL = "openrouter/free"

# ──────────────────────────────────────────────
# Output Settings
# ──────────────────────────────────────────────
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

# ──────────────────────────────────────────────
# Workflow Settings
# ──────────────────────────────────────────────
MAX_TESTER_RETRIES = 3      # Max times the Tester can send code back to Developer
MAX_REVIEWER_RETRIES = 2    # Max times the Reviewer can send code back to Developer

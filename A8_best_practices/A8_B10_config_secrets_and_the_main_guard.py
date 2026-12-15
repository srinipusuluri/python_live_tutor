r"""Python Zero-to-Practice | A8 Python Best Practices | Lesson B10: B10. Config, secrets and the main guard

✅ Best practice: keep secrets (API keys, passwords) out of your code. Read
them from environment variables, and keep real keys out of Git (use .gitignore
and a .env file). Put the start-up code inside if __name__ == '__main__': so
the file can be imported without running.  Also work in a virtual environment
(python -m venv .venv) and list your packages in requirements.txt.

Run:  python A8_B10_config_secrets_and_the_main_guard.py

Expected output:
    MY_API_KEY is not set: set it in your environment, not in the code.
    debug: False | timeout: 10
"""

import os

def load_settings():
    """Read configuration from the environment, with safe defaults."""
    return {
        "api_key": os.getenv("MY_API_KEY"),               # never hard-code this
        "debug": os.getenv("DEBUG", "false").lower() == "true",
        "timeout": int(os.getenv("TIMEOUT_SECONDS", "10")),
    }

def main():
    settings = load_settings()
    if settings["api_key"] is None:
        print("MY_API_KEY is not set: set it in your environment, not in the code.")
    print("debug:", settings["debug"], "| timeout:", settings["timeout"])

if __name__ == "__main__":      # runs only when executed directly, not on import
    main()

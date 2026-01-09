#!/usr/bin/env python
"""
RON Agent Chat UI Entry Point.
Provides a web-based chat interface using crewai-chat-ui.
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables
load_dotenv()
load_dotenv(Path(__file__).parent.parent / '.env')

try:
    from crewai_chat_ui import CrewAIChatUI
    HAS_CHAT_UI = True
except ImportError:
    HAS_CHAT_UI = False
    print("Warning: crewai-chat-ui not installed. Run: pip install crewai-chat-ui")

from .crew import RonCrew


def create_app():
    """
    Create and configure the CrewAI Chat UI application.

    Returns:
        CrewAIChatUI instance configured for RON agent
    """
    if not HAS_CHAT_UI:
        raise ImportError(
            "crewai-chat-ui is required for the chat interface. "
            "Install it with: pip install crewai-chat-ui"
        )

    ron_crew = RonCrew()

    app = CrewAIChatUI(
        crew=ron_crew.crew(),
        title="RON - Virtual Integrity Consultant",
        description=(
            "Ask questions about company policies, ethical guidelines, "
            "and compliance matters. RON will search the knowledge base "
            "and provide guidance with citations."
        ),
        theme="dark"
    )

    return app


def main():
    """Run the chat UI application."""
    if not HAS_CHAT_UI:
        print("Error: crewai-chat-ui is not installed.")
        print("Install it with: pip install crewai-chat-ui")
        print("\nAlternatively, use the CLI mode: python -m crewai_ron.main")
        sys.exit(1)

    port = int(os.getenv("PORT", "8501"))

    print(f"Starting RON Chat UI on port {port}...")
    print(f"Open http://localhost:{port} in your browser")

    app = create_app()
    app.run(port=port)


if __name__ == "__main__":
    main()

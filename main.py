#!/usr/bin/env python
"""
RON Agent CLI Entry Point.
Run the RON CrewAI agent from the command line.
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables
load_dotenv()
load_dotenv(Path(__file__).parent.parent / '.env')

from .crew import RonCrew, run_crew


def run(user_question: str) -> str:
    """
    Run the RON crew with a user question.

    Args:
        user_question: The employee's question

    Returns:
        The agent's response
    """
    return run_crew(user_question)


def main():
    """Interactive CLI mode for RON agent."""
    print("=" * 60)
    print("RON - Virtual Integrity Consultant (CrewAI Edition)")
    print("=" * 60)
    print("Ask questions about company policies, ethics, and compliance.")
    print("Type 'quit' or 'exit' to end the session.\n")

    while True:
        try:
            question = input("You: ").strip()

            if not question:
                continue

            if question.lower() in ['quit', 'exit', 'q']:
                print("\nThank you for using RON. Goodbye!")
                break

            print("\nRON is thinking...\n")
            response = run(question)
            print(f"RON: {response}\n")
            print("-" * 40 + "\n")

        except KeyboardInterrupt:
            print("\n\nSession interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}\n")
            continue


if __name__ == "__main__":
    # Check for single question mode via command line argument
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
        print(f"Question: {question}\n")
        response = run(question)
        print(f"RON: {response}")
    else:
        main()

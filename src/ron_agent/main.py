#!/usr/bin/env python
"""
RON Agent Entry Point for CrewAI Cloud deployment.
Contains required entry points: run, train, replay, test.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables
env_path = Path(__file__).parent.parent.parent / '.env'
load_dotenv(env_path, override=True)

from ron_agent.crew import RonCrew


def run(inputs: dict = None):
    """
    Run the RON crew with inputs.

    This is the main entry point for CrewAI Cloud.

    Args:
        inputs: Dictionary containing 'user_question' key

    Returns:
        The crew execution result
    """
    if inputs is None:
        inputs = {"user_question": "What are the company's gift policies?"}

    crew = RonCrew()
    result = crew.crew().kickoff(inputs=inputs)
    return result


def train(n_iterations: int = 5, filename: str = "training_data.pkl", inputs: dict = None):
    """
    Train the crew for improved performance.

    Args:
        n_iterations: Number of training iterations
        filename: File to save training data
        inputs: Training inputs
    """
    if inputs is None:
        inputs = {"user_question": "What is the policy on accepting gifts from vendors?"}

    try:
        crew = RonCrew()
        crew.crew().train(
            n_iterations=n_iterations,
            filename=filename,
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"Training failed: {e}")


def replay(task_id: str):
    """
    Replay a specific task execution.

    Args:
        task_id: The ID of the task to replay
    """
    try:
        crew = RonCrew()
        crew.crew().replay(task_id=task_id)
    except Exception as e:
        raise Exception(f"Replay failed: {e}")


def test(n_iterations: int = 3, openai_model_name: str = None, inputs: dict = None):
    """
    Test the crew execution.

    Args:
        n_iterations: Number of test iterations
        openai_model_name: Model for evaluation (optional)
        inputs: Test inputs
    """
    if inputs is None:
        inputs = {"user_question": "Can I accept a $50 lunch from a supplier?"}

    try:
        crew = RonCrew()
        crew.crew().test(
            n_iterations=n_iterations,
            openai_model_name=openai_model_name,
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"Test failed: {e}")


def main():
    """Interactive CLI mode for local testing."""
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
            result = run({"user_question": question})
            response = result.raw if hasattr(result, 'raw') else str(result)
            print(f"RON: {response}\n")
            print("-" * 40 + "\n")

        except KeyboardInterrupt:
            print("\n\nSession interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}\n")
            continue


if __name__ == "__main__":
    main()

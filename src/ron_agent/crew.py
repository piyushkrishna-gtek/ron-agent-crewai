"""
RON Agent Crew Definition.
Main CrewAI Crew class for the Virtual Integrity Consultant.
"""

import os
from pathlib import Path

from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task

from dotenv import load_dotenv

from ron_agent.tools.nuclia_tool import NucliaSearchTool

# Load environment variables with override
env_path = Path(__file__).parent.parent.parent / '.env'
load_dotenv(env_path, override=True)


@CrewBase
class RonCrew:
    """RON Agent Crew for policy and compliance guidance."""

    # Path to config files relative to this file
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    def __init__(self):
        """Initialize the RON Crew with LLM and tools."""
        # Configure LLM - using Claude via Anthropic
        self.llm = LLM(
            model=os.getenv("MODEL", "anthropic/claude-sonnet-4-20250514"),
            api_key=os.getenv("ANTHROPIC_API_KEY"),
            max_tokens=4096,
            temperature=0.3
        )

        # Initialize the Nuclia search tool
        self.nuclia_tool = NucliaSearchTool()

    @agent
    def ron_consultant(self) -> Agent:
        """Create the RON consultant agent."""
        return Agent(
            config=self.agents_config['ron_consultant'],
            llm=self.llm,
            tools=[self.nuclia_tool],
            verbose=True
        )

    @task
    def answer_policy_question(self) -> Task:
        """Create the policy question answering task."""
        return Task(
            config=self.tasks_config['answer_policy_question']
        )

    @crew
    def crew(self) -> Crew:
        """Create and return the RON Crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )

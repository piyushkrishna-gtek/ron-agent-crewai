"""
Custom CrewAI Tool for Nuclia Knowledge Base Search.
Wraps the NucliaRAGClient as a CrewAI BaseTool.
"""

from typing import Type, Optional
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

from ron_agent.nuclia_client import NucliaRAGClient


class NucliaSearchInput(BaseModel):
    """Input schema for Nuclia knowledge base search."""
    query: str = Field(
        ...,
        description=(
            "Search query with keywords about company policies, "
            "ethical guidelines, compliance procedures, or integrity topics. "
            "Be specific and include relevant terms from the employee's question."
        )
    )


class NucliaSearchTool(BaseTool):
    """
    CrewAI Tool for searching the company's policy knowledge base using Nuclia.
    """
    name: str = "search_knowledge_base"
    description: str = (
        "Search the company's policy documents and knowledge base. "
        "Use this tool when employees ask about ethical dilemmas, "
        "compliance questions, gift policies, conflicts of interest, "
        "or any company policy-related questions. "
        "Returns relevant policy excerpts with document titles."
    )
    args_schema: Type[BaseModel] = NucliaSearchInput

    _client: Optional[NucliaRAGClient] = None

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._client = NucliaRAGClient()

    def _run(self, query: str) -> str:
        """Execute the knowledge base search."""
        try:
            results = self._client.search(query, limit=5)

            if not results:
                return "No relevant policy documents found for this query. Please try rephrasing or using different keywords."

            formatted = []
            for i, doc in enumerate(results, 1):
                page_info = ""
                if doc.metadata.get('page_number'):
                    page_info = f" (Page {doc.metadata['page_number']})"

                formatted.append(
                    f"**[Document {i}]**: {doc.title}{page_info}\n"
                    f"Relevance: {doc.score:.2f}\n\n"
                    f"{doc.text}\n"
                )

            return "\n---\n".join(formatted)

        except Exception as e:
            return f"Error searching knowledge base: {str(e)}"

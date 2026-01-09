"""
Standalone Nuclia RAG Client for CrewAI Integration.
This is a self-contained copy of the Nuclia client logic.
"""

import os
from typing import Optional, List, Dict, Any
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

# Load from local .env with override
env_path = Path(__file__).parent.parent.parent / '.env'
load_dotenv(env_path, override=True)


@dataclass
class RetrievedDocument:
    """Represents a document retrieved from Nuclia."""
    title: str
    source: str
    text: str
    score: float
    metadata: Dict[str, Any]


class NucliaRAGClient:
    """
    Client for Nuclia Knowledge Box integration using the official SDK.
    """

    def __init__(
        self,
        base_url: Optional[str] = None,
        knowledge_box_id: Optional[str] = None,
        api_key: Optional[str] = None,
        top_k: int = 5
    ):
        """
        Initialize the Nuclia client using the SDK.

        Args:
            base_url: Nuclia API base URL
            knowledge_box_id: Your Knowledge Box ID
            api_key: Nuclia API key
            top_k: Number of results to retrieve (default: 5)
        """
        self.base_url = base_url or os.getenv("NUCLIA_BASE_URL", "https://aws-us-east-2-1.nuclia.cloud/api/v1")
        self.kb_id = knowledge_box_id or os.getenv("NUCLIA_KB_ID")
        self.api_key = api_key or os.getenv("NUCLIA_API_KEY")
        self.top_k = top_k or int(os.getenv("NUCLIA_TOP_K", "5"))

        if not self.api_key:
            raise ValueError("NUCLIA_API_KEY is required")
        if not self.kb_id:
            raise ValueError("NUCLIA_KB_ID is required")

        # Build the KB URL for the SDK
        self.kb_url = f"{self.base_url}/kb/{self.kb_id}"

        # Initialize SDK
        self._init_sdk()

    def _init_sdk(self):
        """Initialize the Nuclia SDK."""
        try:
            from nuclia import sdk
            sdk.NucliaAuth().kb(url=self.kb_url, token=self.api_key)
            self.search_client = sdk.NucliaSearch()
        except Exception as e:
            print(f"[Nuclia] SDK initialization error: {e}", flush=True)
            raise

    def search(
        self,
        query: str,
        limit: Optional[int] = None,
        min_score: float = 0.0
    ) -> List[RetrievedDocument]:
        """
        Search the knowledge base using the Nuclia SDK.

        Args:
            query: Search query
            limit: Maximum number of results (defaults to top_k from config)
            min_score: Minimum relevance score (0-1)

        Returns:
            List of retrieved documents
        """
        from nuclia.sdk.search import AskRequest
        from nucliadb_models.search import ResourceProperties, RagStrategyName

        limit = limit or self.top_k

        try:
            ask_query = AskRequest(
                query=query,
                citations=True,
                top_k=limit,
                prefer_markdown=True,
                rephrase=False,
                show=[ResourceProperties.BASIC, ResourceProperties.VALUES],
                rag_strategies=[
                    {"name": RagStrategyName.NEIGHBOURING_PARAGRAPHS},
                    {"name": RagStrategyName.HIERARCHY}
                ],
            )

            ask_response = self.search_client.ask(query=ask_query)

            documents = []

            if hasattr(ask_response, 'find_result') and ask_response.find_result:
                resources = ask_response.find_result.resources or {}
                for rid, resource in resources.items():
                    title = "Unknown"
                    if hasattr(resource, 'title') and resource.title:
                        title = resource.title

                    if hasattr(resource, 'fields'):
                        for field_id, field_data in resource.fields.items():
                            if hasattr(field_data, 'paragraphs'):
                                for para_id, para in field_data.paragraphs.items():
                                    text = para.text if hasattr(para, 'text') else ""
                                    score = para.score if hasattr(para, 'score') else 0.0

                                    page = None
                                    if hasattr(para, 'position') and para.position:
                                        page = getattr(para.position, 'page_number', None)

                                    if text and score >= min_score:
                                        doc = RetrievedDocument(
                                            title=title,
                                            source=rid,
                                            text=text,
                                            score=score,
                                            metadata={
                                                "field": field_id,
                                                "paragraph": para_id,
                                                "page_number": page
                                            }
                                        )
                                        documents.append(doc)

            # Fallback to answer context if no documents found
            if not documents and hasattr(ask_response, 'answer') and ask_response.answer:
                answer_text = ask_response.answer.decode('utf-8') if isinstance(ask_response.answer, bytes) else str(ask_response.answer)
                if answer_text:
                    documents.append(RetrievedDocument(
                        title="Nuclia Answer",
                        source="ask_response",
                        text=answer_text,
                        score=1.0,
                        metadata={}
                    ))

            documents.sort(key=lambda x: x.score, reverse=True)
            return documents[:limit]

        except Exception as e:
            print(f"[Nuclia] Search error: {e}", flush=True)
            import traceback
            traceback.print_exc()
            return []

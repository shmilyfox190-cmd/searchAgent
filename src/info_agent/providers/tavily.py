from __future__ import annotations

from typing import Any

from info_agent.models import SearchResult
from info_agent.providers.base import SearchProvider


class TavilySearchProvider(SearchProvider):
    def __init__(self, api_key: str, timeout: float = 20.0) -> None:
        self.api_key = api_key
        self.timeout = timeout

    def search(self, query: str, max_results: int) -> list[SearchResult]:
        try:
            import httpx
        except ModuleNotFoundError as exc:
            raise ModuleNotFoundError(
                "httpx is required to run searches. Install project dependencies first."
            ) from exc

        if not self.api_key:
            raise ValueError("TAVILY_API_KEY is missing. Add it to your environment.")

        payload: dict[str, Any] = {
            "api_key": self.api_key,
            "query": query,
            "search_depth": "advanced",
            "include_answer": False,
            "include_raw_content": False,
            "max_results": max_results,
        }

        with httpx.Client(timeout=self.timeout) as client:
            response = client.post("https://api.tavily.com/search", json=payload)
            response.raise_for_status()
            data = response.json()

        results: list[SearchResult] = []
        for item in data.get("results", []):
            results.append(
                SearchResult(
                    title=item.get("title", "").strip(),
                    url=item.get("url", "").strip(),
                    snippet=item.get("content", "").strip(),
                    content=item.get("content", "").strip(),
                    published_at=item.get("published_date"),
                    score=float(item.get("score", 0.0) or 0.0),
                    source="tavily",
                )
            )
        return results

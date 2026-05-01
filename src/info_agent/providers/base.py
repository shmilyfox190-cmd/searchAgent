from __future__ import annotations

from abc import ABC, abstractmethod

from info_agent.models import SearchResult


class SearchProvider(ABC):
    @abstractmethod
    def search(self, query: str, max_results: int) -> list[SearchResult]:
        """Return search results for the given query."""

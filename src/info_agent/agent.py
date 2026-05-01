from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone

from info_agent.config import Settings
from info_agent.models import ResearchReport, SearchResult
from info_agent.providers.base import SearchProvider
from info_agent.providers.tavily import TavilySearchProvider
from info_agent.reporting import build_markdown_report, write_report


class InfoAgent:
    def __init__(
        self,
        provider: SearchProvider | None = None,
        settings: Settings | None = None,
    ) -> None:
        self.settings = settings or Settings.from_env()
        self.provider = provider or TavilySearchProvider(self.settings.tavily_api_key)

    def run(self, query: str) -> tuple[ResearchReport, str]:
        findings = self.provider.search(query, self.settings.max_results)
        ranked = self._rank_findings(query, findings)
        report = ResearchReport(
            query=query,
            created_at=datetime.now(timezone.utc),
            findings=ranked,
            follow_up_questions=self._build_follow_up_questions(query, ranked),
        )
        markdown = build_markdown_report(report)
        write_report(markdown, self.settings.output_dir, query)
        return report, markdown

    def _rank_findings(self, query: str, findings: list[SearchResult]) -> list[SearchResult]:
        query_terms = _tokenize(query)
        boosted_terms = set(query_terms) | set(self.settings.topic_hints)

        ranked: list[SearchResult] = []
        for finding in findings:
            text = " ".join([finding.title, finding.snippet, finding.content]).lower()
            token_counts = Counter(_tokenize(text))
            keyword_score = sum(token_counts.get(term, 0) for term in boosted_terms)
            finding.score = round(finding.score + keyword_score * 0.15, 3)
            ranked.append(finding)

        return sorted(ranked, key=lambda item: item.score, reverse=True)

    def _build_follow_up_questions(
        self,
        query: str,
        findings: list[SearchResult],
    ) -> list[str]:
        follow_ups = [
            f"What changed recently about {query}?",
            f"Which sources are most authoritative for tracking {query} over time?",
        ]
        if findings:
            follow_ups.append(
                f"Which claim from '{findings[0].title}' should be verified independently?"
            )
        return follow_ups


def _tokenize(value: str) -> list[str]:
    return [token for token in "".join(
        char.lower() if char.isalnum() else " " for char in value
    ).split() if token]

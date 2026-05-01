from datetime import datetime, timezone

from info_agent.models import ResearchReport, SearchResult
from info_agent.reporting import build_markdown_report, slugify


def test_slugify_query() -> None:
    assert slugify("Latest AI Agent News!") == "latest-ai-agent-news"


def test_build_markdown_report_contains_sources() -> None:
    report = ResearchReport(
        query="AI agents for market research",
        created_at=datetime(2026, 5, 1, tzinfo=timezone.utc),
        findings=[
            SearchResult(
                title="Example Source",
                url="https://example.com",
                snippet="Important update.",
                score=1.5,
                source="test",
            )
        ],
    )

    markdown = build_markdown_report(report)

    assert "# Research Brief: AI agents for market research" in markdown
    assert "[Example Source](https://example.com)" in markdown

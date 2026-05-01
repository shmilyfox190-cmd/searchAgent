from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class SearchResult:
    title: str
    url: str
    snippet: str
    content: str = ""
    score: float = 0.0
    published_at: str | None = None
    source: str = "unknown"


@dataclass(slots=True)
class ResearchReport:
    query: str
    created_at: datetime
    findings: list[SearchResult] = field(default_factory=list)
    follow_up_questions: list[str] = field(default_factory=list)

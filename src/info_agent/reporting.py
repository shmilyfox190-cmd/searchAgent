from __future__ import annotations

import re
from pathlib import Path

from info_agent.models import ResearchReport, SearchResult


def build_markdown_report(report: ResearchReport) -> str:
    lines: list[str] = [
        f"# Research Brief: {report.query}",
        "",
        f"Generated at: {report.created_at.isoformat()}",
        "",
        "## Top Findings",
        "",
    ]

    if not report.findings:
        lines.extend(
            [
                "No findings were returned for this query.",
                "",
            ]
        )
    else:
        for index, finding in enumerate(report.findings, start=1):
            lines.extend(_format_finding(index, finding))

    lines.extend(["## Follow-up Questions", ""])
    if report.follow_up_questions:
        lines.extend(f"- {question}" for question in report.follow_up_questions)
    else:
        lines.append("- What sources should be monitored next?")

    lines.extend(
        [
            "",
            "## Sources",
            "",
        ]
    )
    if report.findings:
        for finding in report.findings:
            lines.append(f"- [{finding.title}]({finding.url})")
    else:
        lines.append("- No sources recorded.")

    return "\n".join(lines).strip() + "\n"


def write_report(markdown: str, output_dir: Path, query: str) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    safe_name = slugify(query)
    report_path = output_dir / f"{safe_name}.md"
    report_path.write_text(markdown, encoding="utf-8")
    return report_path


def slugify(value: str) -> str:
    compact = re.sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower())
    return compact.strip("-") or "research-brief"


def _format_finding(index: int, finding: SearchResult) -> list[str]:
    lines = [
        f"### {index}. {finding.title or 'Untitled Source'}",
        "",
        f"- URL: {finding.url or 'N/A'}",
        f"- Provider: {finding.source}",
        f"- Relevance Score: {finding.score:.2f}",
    ]
    if finding.published_at:
        lines.append(f"- Published: {finding.published_at}")
    lines.extend(
        [
            "",
            finding.snippet or "No summary available.",
            "",
        ]
    )
    return lines

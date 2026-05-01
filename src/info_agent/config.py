from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

try:
    from dotenv import load_dotenv
except ModuleNotFoundError:  # pragma: no cover - optional during bootstrap
    def load_dotenv() -> bool:
        return False


load_dotenv()


@dataclass(slots=True)
class Settings:
    tavily_api_key: str
    max_results: int = 5
    output_dir: Path = Path("reports")
    topic_hints: tuple[str, ...] = ()

    @classmethod
    def from_env(cls) -> "Settings":
        hints = os.getenv("INFO_AGENT_SEARCH_TOPIC_HINTS", "")
        return cls(
            tavily_api_key=os.getenv("TAVILY_API_KEY", ""),
            max_results=int(os.getenv("INFO_AGENT_MAX_RESULTS", "5")),
            output_dir=Path(os.getenv("INFO_AGENT_OUTPUT_DIR", "reports")),
            topic_hints=tuple(
                hint.strip().lower()
                for hint in hints.split(",")
                if hint.strip()
            ),
        )

from __future__ import annotations

import argparse

from info_agent.agent import InfoAgent
from info_agent.config import Settings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="info-agent",
        description="Collect information and generate an English Markdown research brief.",
    )
    parser.add_argument("query", help="Research topic or question")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    settings = Settings.from_env()
    agent = InfoAgent(settings=settings)
    _, markdown = agent.run(args.query)
    print(markdown)


if __name__ == "__main__":
    main()

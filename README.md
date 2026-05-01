# Info Agent

Info Agent is a small English-first research project that collects web search results, extracts the most relevant findings, and writes a clean Markdown brief.

## What It Does

- Accepts a research topic from the command line
- Calls a search provider to gather sources
- Scores and sorts findings by relevance
- Produces a readable Markdown report with key findings and source links

## Project Structure

```text
src/info_agent/
  agent.py
  cli.py
  config.py
  models.py
  reporting.py
  providers/
    base.py
    tavily.py
tests/
```

## Quick Start

1. Create and activate a virtual environment.
2. Install the project:

```bash
pip install -e .[dev]
```

3. Copy the environment template:

```bash
cp .env.example .env
```

4. Add your `TAVILY_API_KEY` to `.env`.

5. Run the agent:

```bash
info-agent "latest developments in open-source browser agents"
```

Or:

```bash
python -m info_agent.cli "latest developments in open-source browser agents"
```

## Example Output

The agent writes a report to `reports/` and prints it to the terminal. Each report includes:

- A title
- A generated timestamp
- Top findings
- A short source table
- A next-step section for follow-up research

## Configuration

Environment variables:

- `TAVILY_API_KEY`: API key for Tavily Search
- `INFO_AGENT_MAX_RESULTS`: number of search results to request, default `5`
- `INFO_AGENT_OUTPUT_DIR`: report output directory, default `reports`
- `INFO_AGENT_SEARCH_TOPIC_HINTS`: optional comma-separated keywords to boost relevance

## Notes

- The default provider is Tavily because it returns search results with useful snippets.
- The scoring logic is intentionally simple so the project is easy to extend.
- If you want, the next step can be adding an LLM-based synthesis layer or a web UI.

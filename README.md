# AgentBench

Browser Agent Evaluation Harness. Score how well browser-based AI agents perform on real web tasks.

## Why

Browser agents (like Dex, Browser Use, OpenAI Operator) are becoming powerful — but there's no standard way to measure if they actually work reliably. AgentBench defines a set of benchmark tasks and a scoring methodology.

## Tasks

| Task | What It Tests | Weight |
|------|--------------|--------|
| Form Fill | Fill and submit a contact form with correct fields | 1x |
| Data Extraction | Extract filtered rows from a data table | 1x |
| Multi-Step Wizard | Complete a 3-step setup wizard | 2x |
| Search & Navigate | Search and extract results from a search page | 1x |

## Usage

```bash
# Install
pip install httpx rich pyyaml

# Start the benchmark server and run eval
python -m agentbench.cli

# With custom agent name
python -m agentbench.cli --agent "Dex-v0.3" --port 8765

# Manual: open http://127.0.0.1:8765 in your browser,
# have your agent complete each task, then re-run the CLI
# with the same port to check submissions.
```

## How It Works

1. **Server mode** — Spins up test pages (form, table, wizard, search)
2. **Agent interacts** — Your browser agent visits each page and completes the task
3. **Scores recorded** — Submissions are logged at `/api/scores`
4. **Report generated** — CLI checks scores and produces a report

## Extending

Add new tasks in `agentbench/tasks.py` and create a template in `agentbench/templates/`.

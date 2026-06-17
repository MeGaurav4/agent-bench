# agent-bench
> Browser Agent Benchmark — evaluate AI agents on real web tasks

```
Tasks:        50
Categories:   navigation, form-fill, e2e-purchase, search, scraping
Agents:       open to any browser-based agent
Eval mode:    headless Chromium + DOM snapshots
```

## Overview
A benchmark suite for browser-based AI agents. Defines 50 realistic web tasks across 5 categories (navigation, form completion, e-commerce flow, search, data extraction) with deterministic success criteria and reproducible evaluation harness.

## Features
- 50 tasks with graded difficulty (easy → hard)
- 5 categories of web interaction
- Headless Chromium evaluator with DOM snapshots
- Deterministic scoring (success / partial / fail)
- Pluggable agent API — bring your own agent

## Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## Installation
```bash
git clone https://github.com/MeGaurav4/agent-bench.git
cd agent-bench
pip install -r requirements.txt
playwright install chromium
```

## Usage
```bash
python -m agent_bench.run --agent my_agent --tasks all
python -m agent_bench.run --agent my_agent --category form-fill
```

## License
MIT
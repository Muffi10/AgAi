# ⚡ ASTRA — Autonomous Task-Solving & Reasoning Agent

A production-grade autonomous agent built with Streamlit + Claude API.

## Features
- **6 Tools**: Web Search (DuckDuckGo), Python Code Executor, Web Scraper, Calculator, Data Analyzer, File Manager
- **Dynamic Re-planning**: detects tool failures and automatically retries with alternative strategies
- **Full Reasoning Trace**: every THINK / TOOL / REPLAN / ERROR / DONE step is logged and displayed live
- **10 Benchmark Tasks**: pre-built tasks across Data Analysis, Research, Math, Algorithms, Finance, Science
- **Beautiful Dark UI**: Syne + Space Mono, live streaming trace panel

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Get a free Anthropic API key
Sign up at https://console.anthropic.com — free tier available.

### 3. Run
```bash
streamlit run app.py
```

### 4. Enter your API key in the sidebar and start running tasks!

## Project Structure
```
agent_app/
├── app.py              # Streamlit UI (Task Runner, Benchmark, History tabs)
├── agent_core.py       # Agent loop, 6 tool implementations, trace logging
├── benchmark_tasks.py  # 10 diverse benchmark task definitions
└── requirements.txt    # streamlit + anthropic (all free)
```

## Tools
| Tool | Description | API Key? |
|------|-------------|----------|
| Web Search | DuckDuckGo instant answers | ❌ Free |
| Code Executor | Python sandbox (math, pandas, numpy) | ❌ Free |
| Web Scraper | HTTP fetch + HTML stripping | ❌ Free |
| Calculator | Math expressions + trig/log | ❌ Free |
| Data Analyzer | JSON stats (mean/median/stdev) | ❌ Free |
| File Manager | Read/write /tmp workspace | ❌ Free |

## Architecture
```
User Task
    │
    ▼
ASTRA Agent (agentic loop)
    │
    ├── PLAN: Claude reasons about steps
    │
    ├── ACT: Tool call (web_search / code_executor / ...)
    │
    ├── OBSERVE: Parse tool result
    │
    ├── RE-PLAN: If error detected → try alternative tool/approach
    │
    └── ANSWER: Synthesise all observations → final response
```

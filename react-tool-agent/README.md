# ReAct Tool-Calling Agent

A practical implementation of the **ReAct (Reason + Act)** agent pattern using Gemini and LangChain tool calling.

## What it demonstrates
- The model decides whether a tool is needed.
- It calls a Python tool, observes the result, and continues reasoning.
- It returns a final response grounded in tool output.

## Available tools
- `calculate`: safe basic arithmetic.
- `get_current_utc_time`: current UTC timestamp.
- `count_words`: word and character counts.

## Run

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
cp .env.example .env
# Add your Gemini API key to .env
python app.py
```

Example prompts: `What is (125 * 4) / 5?`, `What time is it in UTC?`, or `Count the words in: agents can call tools`.

## Flow

```text
User request → LLM decides → Tool call → Tool result (observation)
                         ↑                         ↓
                         └──── next reasoning step ┘
                                      ↓
                                Final answer
```

The tools are local demonstrations; this project does not connect to external booking, payment, or production systems.

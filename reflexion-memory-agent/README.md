# Reflexion-Inspired Memory Agent

A learning-oriented implementation inspired by the **Reflexion** agent pattern. It stores task episodes and self-critiques in SQLite, retrieves relevant past reflections, and uses them to inform future responses.

## What it demonstrates
- Persistent episodic memory across application restarts.
- Retrieval of relevant prior tasks using lightweight keyword matching.
- A separate reflection step that records lessons for future tasks.
- Memory-informed responses on later interactions.

## Run

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
cp .env.example .env
# Add your Gemini API key to .env
python app.py
```

The SQLite database `agent_memory.db` is created automatically. Ask related questions in separate runs to see previous reflections retrieved.

## Flow

```text
New task → Retrieve relevant episodes → Generate answer
                                      ↓
                               Critique / reflection
                                      ↓
                             Save episode to SQLite
                                      ↓
                         Reuse reflection on future tasks
```

This is a compact Reflexion-inspired demo, not a full reproduction of the research system. Retrieval is keyword-based rather than vector search, and the agent does not autonomously execute external actions.

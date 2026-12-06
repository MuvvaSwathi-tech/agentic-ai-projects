"""Persistent episodic memory for the Reflexion-style learning agent."""
import sqlite3
from pathlib import Path
from datetime import datetime, timezone


class AgentMemory:
    def __init__(self, db_path: str = "agent_memory.db"):
        self.db_path = str(Path(db_path))
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS episodes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task TEXT NOT NULL,
                    answer TEXT NOT NULL,
                    reflection TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def add_episode(self, task: str, answer: str, reflection: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO episodes(task, answer, reflection, created_at) VALUES (?, ?, ?, ?)",
                (task, answer, reflection, datetime.now(timezone.utc).isoformat()),
            )

    def search(self, query: str, limit: int = 5) -> list[dict]:
        # Lightweight keyword retrieval keeps this example dependency-free.
        terms = [term.lower() for term in query.split() if len(term) > 2]
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT task, answer, reflection, created_at FROM episodes ORDER BY id DESC LIMIT 100"
            ).fetchall()
        scored = []
        for task, answer, reflection, created_at in rows:
            haystack = f"{task} {answer} {reflection}".lower()
            score = sum(1 for term in terms if term in haystack)
            if score:
                scored.append((score, {"task": task, "answer": answer, "reflection": reflection, "created_at": created_at}))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [item[1] for item in scored[:limit]]

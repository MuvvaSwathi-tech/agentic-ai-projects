"""A compact Reflexion-inspired agent with persistent episodic memory."""
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from memory import AgentMemory


class ReflexionMemoryAgent:
    def __init__(self, db_path: str = "agent_memory.db"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("Set GEMINI_API_KEY in your environment or .env file.")
        self.llm = ChatGoogleGenerativeAI(
            model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
            google_api_key=api_key,
            temperature=0.3,
        )
        self.memory = AgentMemory(db_path)

    def _ask(self, system_prompt: str, user_prompt: str) -> str:
        result = self.llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ])
        return result.content if isinstance(result.content, str) else str(result.content)

    def run(self, task: str) -> dict:
        memories = self.memory.search(task)
        memory_context = "\n".join(
            f"- Earlier task: {m['task']}\n  Reflection: {m['reflection']}" for m in memories
        ) or "No relevant past episodes found."

        draft = self._ask(
            "You are a careful assistant. Use relevant past reflections when useful. "
            "Do not pretend that past memories are guaranteed to be correct.",
            f"Relevant episodic memory:\n{memory_context}\n\nCurrent task:\n{task}\n\nProvide your best answer.",
        )
        reflection = self._ask(
            "You are a self-critique component in a Reflexion-style agent. "
            "Identify one concrete lesson, limitation, or improvement for future similar tasks. "
            "Do not invent errors; if the answer is sound, state what worked.",
            f"Task: {task}\nDraft answer: {draft}\nWrite a concise reflection for future use.",
        )
        self.memory.add_episode(task, draft, reflection)
        return {"answer": draft, "reflection_saved": reflection, "memories_used": len(memories)}

"""A ReAct-style agent: reason, choose a tool, observe its result, then respond."""
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from tools import calculator, current_utc_time, word_count


@tool
def calculate(expression: str) -> str:
    """Calculate a basic arithmetic expression. Example: (125 * 4) / 5."""
    return calculator(expression)


@tool
def get_current_utc_time() -> str:
    """Get the current UTC date and time."""
    return current_utc_time()


@tool
def count_words(text: str) -> str:
    """Count words and characters in a text."""
    return word_count(text)


TOOLS = [calculate, get_current_utc_time, count_words]
TOOL_MAP = {item.name: item for item in TOOLS}


class ReActAgent:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("Set GEMINI_API_KEY in your environment or .env file.")
        base_llm = ChatGoogleGenerativeAI(
            model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
            google_api_key=api_key,
            temperature=0.2,
        )
        self.llm = base_llm.bind_tools(TOOLS)

    def run(self, question: str, max_steps: int = 6) -> str:
        messages = [
            SystemMessage(content=(
                "You are a helpful ReAct agent. Solve requests by deciding when a tool is needed. "
                "Use tools for calculations, current UTC time, and word counts. "
                "Observe tool results before giving a concise answer. Never claim a tool ran if it did not."
            )),
            HumanMessage(content=question),
        ]
        for _ in range(max_steps):
            response = self.llm.invoke(messages)
            messages.append(response)
            calls = getattr(response, "tool_calls", []) or []
            if not calls:
                return response.content if isinstance(response.content, str) else str(response.content)
            for call in calls:
                name = call.get("name")
                args = call.get("args", {})
                tool_id = call.get("id", name or "tool-call")
                if name not in TOOL_MAP:
                    result = f"Unknown tool: {name}"
                else:
                    try:
                        result = TOOL_MAP[name].invoke(args)
                    except Exception as exc:
                        result = f"Tool error: {exc}"
                messages.append(ToolMessage(content=str(result), tool_call_id=tool_id))
        return "I reached the tool-call limit before completing the request. Please narrow the task."

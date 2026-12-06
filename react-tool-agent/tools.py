"""Small, safe tools that the ReAct agent can call."""
from datetime import datetime, timezone
from math import isfinite


def calculator(expression: str) -> str:
    """Evaluate basic arithmetic. Supports numbers and +, -, *, /, **, and parentheses."""
    allowed = set("0123456789.+-*/() %")
    if not expression or any(ch not in allowed for ch in expression):
        return "Error: only basic arithmetic characters are allowed."
    try:
        # No builtins or names are exposed to the expression.
        value = eval(expression, {"__builtins__": {}}, {})
        if not isinstance(value, (int, float)) or not isfinite(value):
            return "Error: expression did not produce a finite number."
        return str(value)
    except Exception as exc:
        return f"Calculation error: {exc}"


def current_utc_time() -> str:
    """Return the current time in UTC using an ISO-8601 timestamp."""
    return datetime.now(timezone.utc).isoformat()


def word_count(text: str) -> str:
    """Count words and characters in the supplied text."""
    return f"Words: {len(text.split())}; characters: {len(text)}"

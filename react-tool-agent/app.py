from dotenv import load_dotenv
from agent import ReActAgent

load_dotenv()

if __name__ == "__main__":
    agent = ReActAgent()
    print("ReAct Tool Agent — type 'exit' to quit")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if question:
            try:
                print("\nAgent:", agent.run(question))
            except Exception as exc:
                print(f"Agent error: {exc}")

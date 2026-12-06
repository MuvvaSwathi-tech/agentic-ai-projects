from dotenv import load_dotenv
from agent import ReflexionMemoryAgent

load_dotenv()

if __name__ == "__main__":
    agent = ReflexionMemoryAgent()
    print("Reflexion Memory Agent — type 'exit' to quit")
    while True:
        task = input("\nYou: ").strip()
        if task.lower() in {"exit", "quit"}:
            break
        if task:
            try:
                result = agent.run(task)
                print("\nAgent:", result["answer"])
                print(f"\nMemory: saved a reflection; used {result['memories_used']} relevant episode(s).")
            except Exception as exc:
                print(f"Agent error: {exc}")

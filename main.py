from orchestrator import Orchestrator

if __name__ == "__main__":
    topic = input("Enter blog topic: ")

    orchestrator = Orchestrator()
    result = orchestrator.run_pipeline(topic)

    print("\n--- FINAL OUTPUT ---\n")
    print(result)
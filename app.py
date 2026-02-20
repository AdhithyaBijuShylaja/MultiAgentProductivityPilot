from dotenv import load_dotenv
load_dotenv()

from agents.retriever_agent import HRRetrieverAgent
from agents.process_agent import HRProcessAgent
from agents.orchestrator import OrchestratorAgent
from memory.conversation_memory import ConversationMemory


def main():
    memory = ConversationMemory(max_turns=8)

    orchestrator = OrchestratorAgent()
    retriever = HRRetrieverAgent()
    process_agent = HRProcessAgent()

    print("Multi-Agent HR Onboarding Productivity Copilot (CLI)")
    print("Type 'exit' to quit.\n")

    while True:
        user_query = input("You: ").strip()
        if not user_query:
            continue
        if user_query.lower() in {"exit", "quit"}:
            break

        memory.add_user(user_query)

        intent, reason = orchestrator.classify_intent(user_query, memory.context_text())

        # Always retrieve grounding docs (enterprise-safe default)
        docs = retriever.retrieve(user_query)

        # Use process agent for anything non-trivial
        if intent in {"process", "escalation", "unknown", "faq"}:
            answer = process_agent.reason(docs, user_query, memory.context_text())
        else:
            answer = process_agent.reason(docs, user_query, memory.context_text())

        memory.add_assistant(answer)

        print(f"\n[Intent: {intent} | Router reason: {reason}]")
        print("\nAssistant:\n")
        print(answer)
        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    main()

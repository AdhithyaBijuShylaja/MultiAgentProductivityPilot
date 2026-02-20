from dotenv import load_dotenv
load_dotenv()

from typing import Literal, Tuple
from langchain_openai import ChatOpenAI

Intent = Literal["faq", "process", "escalation", "unknown"]


class OrchestratorAgent:
    """
    Decides which downstream agent(s) should handle the request.
    Keeps routing separate from doing the work.
    """

    def __init__(self):
        self.llm = ChatOpenAI(temperature=0.0, model="gpt-4o-mini")

    def classify_intent(self, user_query: str, memory_context: str) -> Tuple[Intent, str]:
        prompt = f"""
You are an intent router for an HR onboarding copilot.
Classify the user's intent into ONE of:
- faq (simple question)
- process (needs step-by-step workflow)
- escalation (delay/issue/complaint, needs escalation rules)
- unknown

Return ONLY:
intent=<one word>
reason=<one short line>

Conversation context:
{memory_context}

User query:
{user_query}
"""
        resp = self.llm.invoke(prompt).content.strip()

        intent = "unknown"
        reason = resp

        for line in resp.splitlines():
            line = line.strip()
            if line.startswith("intent="):
                intent = line.split("=", 1)[1].strip()
            if line.startswith("reason="):
                reason = line.split("=", 1)[1].strip()

        if intent not in {"faq", "process", "escalation", "unknown"}:
            intent = "unknown"

        return intent, reason

from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI


class HRProcessAgent:
    def __init__(self):
        self.llm = ChatOpenAI(temperature=0.2, model="gpt-4o-mini")

    def reason(self, retrieved_docs, user_query: str, memory_context: str = "") -> str:
        context = "\n\n".join([doc.page_content for doc in retrieved_docs])

        prompt = f"""
You are an HR process expert.

Rules:
- Use ONLY the provided HR POLICY CONTENT.
- If information is missing, say "Not specified in provided policy" instead of guessing.
- Output must be actionable and structured.

Return sections:
A) Summary (2 lines)
B) Process Steps (numbered)
C) Roles & Responsibilities
D) Decision Points
E) Escalation Rules
F) What can be automated vs requires human approval

Conversation context (for continuity):
{memory_context}

HR POLICY CONTENT:
{context}

USER QUERY:
{user_query}
"""
        return self.llm.invoke(prompt).content

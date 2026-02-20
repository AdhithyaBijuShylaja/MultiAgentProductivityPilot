from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class ConversationMemory:
    max_turns: int = 8
    turns: List[Dict[str, str]] = field(default_factory=list)

    def add_user(self, text: str) -> None:
        self.turns.append({"role": "user", "content": text})
        self._trim()

    def add_assistant(self, text: str) -> None:
        self.turns.append({"role": "assistant", "content": text})
        self._trim()

    def context_text(self) -> str:
        # Simple stable context, no LangChain memory dependency
        lines = []
        for t in self.turns:
            prefix = "User" if t["role"] == "user" else "Assistant"
            lines.append(f"{prefix}: {t['content']}")
        return "\n".join(lines)

    def _trim(self) -> None:
        if len(self.turns) > self.max_turns * 2:
            # keep last max_turns user+assistant pairs
            self.turns = self.turns[-self.max_turns * 2 :]

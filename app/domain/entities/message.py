from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Message:
    content: str = None
    user: str = None

    def to_dict(self) -> dict:
        return {
            "content": self.content,
            "user": self.user,
        }

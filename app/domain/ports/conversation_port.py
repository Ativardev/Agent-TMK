from abc import ABC, abstractmethod
from app.domain.entities.message import Message


class ConversationPort(ABC):
    @abstractmethod
    async def handle_message(self, message: Message) -> str:
        pass

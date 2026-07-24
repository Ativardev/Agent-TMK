from app.domain.entities.message import Message
from app.domain.entities.payload import Payload


def map_chat_payload(payload: Payload) -> Message:
    return Message(
        content=payload.get("content"),
        user=payload.get("user"),
    )

from app.domain.ports.conversation_port import ConversationPort
from app.domain.entities.message import Message


class ManageConversation:
    def __init__(self, conversation_port: ConversationPort):
        self.conversation_port = conversation_port

    async def process_message(self, message: Message) -> str:
        try:
            response = await self.conversation_port.handle_message(message)
        except Exception as e:
            print(e)
            # Loguear el error y retornar mensaje de fallback
            response = {
                "status": "error",
                "message": (
                    "🚨 Oops! Something went wrong while processing your message.\n"
                    f"Details: {str(e)}\n"
                    "Please try again or contact support if the issue persists."
                ),
            }
        return response

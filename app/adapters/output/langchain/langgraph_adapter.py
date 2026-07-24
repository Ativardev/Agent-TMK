from langchain_core.messages import HumanMessage
from app.domain.ports.conversation_port import ConversationPort
from app.infrastructure.langchain.langchain_config import get_chat_openai
from app.domain.entities.message import Message


class LangGraphAdapter(ConversationPort):
    async def handle_message(self, message: Message) -> str:
        try:
            print("Estoy recibiendo ", message.content)
            messages = [HumanMessage(content=message.content)]
            config = {"configurable": {"thread_id": message.user}}
            agent = get_chat_openai()
            response = await agent.ainvoke({"messages": messages}, config=config)
            ai_message = response["messages"][-1]
            response_text = ai_message.content
            print("Estoy respondiendo ", response_text)
            if response_text is None:
                return {
                    "status": "error",
                    "message": (
                        f"🚨 No response from the agent for user '{message.user}', "
                    ),
                }

            return response_text

        except Exception as e:
            print("Error processing message:", e)
            return {
                "status": "error",
                "message": (
                    f"🚨 Error while processing message from user '{message.user}'.\n"
                    f"Error Details: {str(e)}\n"
                    "Please try again or contact support if the issue persists."
                ),
            }

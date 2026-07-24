from app.applications.use_cases.manage_conversation import ManageConversation
from app.adapters.output.langchain.langgraph_adapter import LangGraphAdapter
from app.domain.entities.payload import Payload
from app.adapters.input.chat_mapper import map_chat_payload


# initial adapter and use case
conversation_port = LangGraphAdapter()

manage_conversation = ManageConversation(conversation_port=conversation_port)


async def process_content(payload: Payload) -> str:
    message = map_chat_payload(payload)
    # 1. process message with the case use
    response_text = await manage_conversation.process_message(message)

    # 2. prepare webhook payload
    webhook_payload = {
        "from": "assistant",
        "message": response_text,
    }

    # 3. return success
    return webhook_payload

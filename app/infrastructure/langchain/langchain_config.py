from app.config import settings
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from app.domain.prompts.tmk_prompt import AVA_PROMPT
from app.infrastructure.tools.nizaCategoriesTool import classify_text
from app.infrastructure.tmk_countries import site_facts


checkpointer = InMemorySaver()


def get_chat_openai():

    model = ChatOpenAI(
        model=settings.OPENAI_MODEL,
        api_key=settings.OPENAI_API_KEY,
        temperature=settings.OPENAI_TEMPERATURE,
        timeout=120,
    )
    facts = site_facts()
    prompt = (
        AVA_PROMPT.replace("{TRADEMARK_COUNTRIES}", str(facts["countries"]))
        .replace("{LAW_FIRMS}", str(facts["law_firms"]))
        .replace("{COUNTRY_COVERAGE}", facts["coverage"] or "- (list unavailable right now)")
    )
    agent = create_agent(
        model,
        system_prompt=prompt,
        tools=[classify_text],
        checkpointer=checkpointer,
        name="AVA",
    )
    return agent

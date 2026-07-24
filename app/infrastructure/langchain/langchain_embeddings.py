from langchain_openai import OpenAIEmbeddings
from app.config import settings

embeddings = OpenAIEmbeddings(
    model=settings.OPENAI_EMBEDDINGS_MODEL, api_key=settings.OPENAI_API_KEY
)

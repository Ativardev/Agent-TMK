from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # GENERAL -------------
    APP_NAME: str
    ENV: str
    DEBUG: bool

    # OPENAI
    OPENAI_API_KEY: str
    OPENAI_MODEL: str
    OPENAI_TEMPERATURE: float
    OPENAI_EMBEDDINGS_MODEL: str

    # API
    API_BASE_URL: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    # Provider config
    OPENAI_BASE_URL: str = "https://openrouter.ai/api/v1"
    OPENAI_API_KEY: str = "CHANGEME"
    MODEL_NAME: str = "qwen2.5-7b-instruct"
    # Telegram bot
    TELEGRAM_BOT_TOKEN: str = "CHANGEME"
    # Backend URL the bot will call
    BACKEND_URL: str = "http://localhost:8000"
    # Prompts, lessons & memory
    PROMPTS_DIR: str = "app/core/prompts"
    LESSONS_DIR: str = "app/core/lessons"
    MEMORY_MAX_MESSAGES: int = 20  # keep last N messages per user


settings = Settings()



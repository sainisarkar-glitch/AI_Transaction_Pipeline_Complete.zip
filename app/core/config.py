from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "AI Transaction Processing Pipeline"
    environment: str = "development"
    database_url: str = "postgresql://postgres:postgres@db:5432/transactions_db"
    redis_url: str = "redis://redis:6379/0"
    llm_provider: str = "fallback"
    gemini_api_key: str | None = None

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()

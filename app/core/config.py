from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "AI Knowledge Platform"
    environment: str = "development"
    database_url: str = "postgresql://user:pass@localhost:5432/ai_knowledge"
    qdrant_url: str = "http://localhost:6333"
    redis_url: str = "redis://localhost:6379/0"

    class Config:
        env_file = ".env"


settings = Settings()

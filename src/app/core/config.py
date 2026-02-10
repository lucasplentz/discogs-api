from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    discogs_token: str = ""
    discogs_base_url: str = "https://api.discogs.com"
    user_agent: str = "discogs-api/0.1"
    discogs_retry_attempts: int = 3
    discogs_base_backoff: float = 0.5

    class Config:
        env_file = ".env"


settings = Settings()
if not settings.discogs_token:
    raise RuntimeError("DISCOGS_TOKEN not set")


from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Defaults to a local SQLite file for easy dev/testing. Point this at a
    # real Postgres/MySQL URL for production -- SQLAlchemy handles both
    # without any code changes.
    database_url: str = "sqlite:///./resume_analyzer.db"

    gemini_api_key: str = ""
    jwt_secret: str = "dev-secret-change-me"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 24


settings = Settings()

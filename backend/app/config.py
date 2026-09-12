from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Defaults to a local SQLite file for easy dev/testing. Point this at a
    # real Postgres/MySQL URL for production -- SQLAlchemy handles both
    # without any code changes.
    database_url: str = "sqlite:///./resume_analyzer.db"

    gemini_api_key: str = ""
    # Must be >= 32 bytes for HS256 (PyJWT warns below this -- confirmed by
    # actually triggering InsecureKeyLengthWarning during testing with the
    # old 20-byte default). Always override this in production via .env.
    jwt_secret: str = "dev-only-insecure-default-change-me-in-prod"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60 * 24


settings = Settings()

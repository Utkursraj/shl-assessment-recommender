from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "SHL Assessment Recommender"
    app_version: str = "0.1.0"
    environment: str = "local"

    max_recommendations: int = 10
    min_recommendations: int = 1

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "AI Form Agent"
    APP_VERSION: str = "1.0.0"

    DATABASE_URL: str

    GEMINI_API_KEY: str = ""
    SECRET_KEY: str = "change_this_later"
    FRONTEND_ORIGINS: str = "http://localhost:5173"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()

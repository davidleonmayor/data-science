from pathlib import Path

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"


class Settings(BaseSettings):
    # Env config
    PORT: int
    
    # Mongo
    MONGO_URL: str
    MONGO_DATABASE: str

    # OpenAI
    OPENAI_API_KEY: SecretStr

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @field_validator("MONGO_URL", "MONGO_DATABASE")
    @classmethod
    def validate_non_empty_string(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("La variable no puede estar vacía")

        return value

    @field_validator("OPENAI_API_KEY")
    @classmethod
    def validate_openai_api_key(cls, value: SecretStr) -> SecretStr:
        if not value.get_secret_value().strip():
            raise ValueError("OPENAI_API_KEY no puede estar vacía")

        return value


settings = Settings()
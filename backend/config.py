from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    openai_api_key: str
    upload_dir: str = "./uploads"
    clips_dir: str = "./clips"

    class Config:
        env_file = ".env"


settings = Settings()

# Create directories if they don't exist
Path(settings.upload_dir).mkdir(parents=True, exist_ok=True)
Path(settings.clips_dir).mkdir(parents=True, exist_ok=True)

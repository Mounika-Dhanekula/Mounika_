from pydantic import BaseModel
import os
from datetime import timedelta


class Settings(BaseModel):
    app_name: str = "HealthSync API"
    debug: bool = os.getenv("DEBUG", "false").lower() == "true"

    # Security
    secret_key: str = os.getenv("SECRET_KEY", "change-me-in-production")
    access_token_expire_minutes: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    algorithm: str = os.getenv("ALGORITHM", "HS256")

    # Database
    sqlite_db: str = os.getenv("SQLITE_DB", "sqlite:///./healthsync.db")

    @property
    def access_token_expire(self) -> timedelta:
        return timedelta(minutes=self.access_token_expire_minutes)


settings = Settings()
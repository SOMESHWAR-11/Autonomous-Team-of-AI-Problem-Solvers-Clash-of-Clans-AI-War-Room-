
import os
from pathlib import Path
from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BACKEND_DIR / ".env")


class Settings:
    PROJECT_NAME = os.getenv(
        "PROJECT_NAME",
        "Clash of Clans AI War Room"
    )

    PROJECT_VERSION = os.getenv(
        "PROJECT_VERSION",
        "0.1.0"
    )

    API_PREFIX = "/api/v1"

    ENVIRONMENT = os.getenv(
        "ENVIRONMENT",
        "development"
    )

    DEBUG = os.getenv(
        "DEBUG",
        "true"
    ).lower() == "true"


settings = Settings()

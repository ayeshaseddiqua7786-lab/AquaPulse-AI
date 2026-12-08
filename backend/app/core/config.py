"""Core configuration loaded from environment variables and optional .env file."""

from functools import lru_cache
import os
from pathlib import Path
from typing import List


def _load_dotenv(env_path: Path) -> None:
    """Populate os.environ from a local .env file without overriding existing vars."""
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


class Settings:
    """Application settings resolved from environment variables."""

    def __init__(self) -> None:
        backend_root = Path(__file__).resolve().parents[2]
        _load_dotenv(backend_root / ".env")

        self.app_name: str = os.getenv("APP_NAME", "AquaPulse AI API")
        self.app_env: str = os.getenv("APP_ENV", "development")
        self.host: str = os.getenv("HOST", "0.0.0.0")
        self.port: int = int(os.getenv("PORT", "8000"))

        raw_origins = os.getenv(
            "CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000"
        )
        self.cors_origins: List[str] = [
            origin.strip() for origin in raw_origins.split(",") if origin.strip()
        ]

        self.llm_provider: str = os.getenv("LLM_PROVIDER", "demo").strip().lower()
        self.llm_api_key: str = os.getenv("LLM_API_KEY", "").strip()
        self.llm_model: str = os.getenv("LLM_MODEL", "gpt-4o-mini").strip()
        self.llm_base_url: str = os.getenv("LLM_BASE_URL", "").strip()
        self.llm_timeout_seconds: float = float(
            os.getenv("LLM_TIMEOUT_SECONDS", "25")
        )

    @property
    def is_live_ai_enabled(self) -> bool:
        """True only when a non-demo provider and non-empty API key are configured."""
        return bool(self.llm_api_key) and self.llm_provider in {
            "openai",
            "openai_compatible",
            "gemini",
        }


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()

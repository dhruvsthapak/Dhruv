"""Central settings loaded from environment. Localhost single-user by design."""
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parents[2]
PROJECT_ROOT = BACKEND_DIR.parent
DATA_DIR = BACKEND_DIR / "data"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=str(PROJECT_ROOT / ".env"), extra="ignore")

    bearer_token: str = "dev-token-change-me"
    # Relative paths in .env are resolved against the pipeline-os project root
    # (not the process cwd), so `make dev` and `pytest` agree on the same DB
    # file regardless of which directory they're launched from.
    db_path: str = "backend/data/pipeline.db"
    tz: str = "Asia/Kolkata"
    anthropic_api_key: str | None = None
    openai_api_key: str | None = None
    host: str = "127.0.0.1"
    port: int = 8000
    salary_floor_lpa: float = 12.0
    salary_target_min_lpa: float = 14.0
    salary_target_max_lpa: float = 18.0
    connector_poll_delay_seconds: float = 2.0
    sync_hour_local: int = 2  # nightly connector sweep hour

    @property
    def resolved_db_path(self) -> Path:
        path = Path(self.db_path)
        return path if path.is_absolute() else (PROJECT_ROOT / path)

    @property
    def database_url(self) -> str:
        return f"sqlite:///{self.resolved_db_path}"


settings = Settings()
settings.resolved_db_path.parent.mkdir(parents=True, exist_ok=True)

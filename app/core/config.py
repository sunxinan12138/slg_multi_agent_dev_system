import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class Settings:
    app_name: str = os.getenv("APP_NAME", "SLG Multi-Agent Dev System")
    app_env: str = os.getenv("APP_ENV", "local")
    llm_provider: str = os.getenv("LLM_PROVIDER", "mock")
    feishu_webhook_url: Optional[str] = os.getenv("FEISHU_WEBHOOK_URL") or None
    max_scan_files: int = int(os.getenv("MAX_SCAN_FILES", "500"))

settings = Settings()

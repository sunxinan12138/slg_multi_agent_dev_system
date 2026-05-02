from app.core.config import settings
from app.llm.mock import MockLLMClient
from app.llm.base import LLMClient

def get_llm() -> LLMClient:
    return MockLLMClient()

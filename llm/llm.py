from functools import lru_cache

from langchain_core.language_models import BaseChatModel
from langchain_openrouter import ChatOpenRouter

DEFAULT_MODEL = "google/gemma-4-31b-it"


@lru_cache
def get_llm(model: str = DEFAULT_MODEL) -> BaseChatModel:
    """Return a shared chat model per model name, so its HTTP client is reused."""
    return ChatOpenRouter(model=model)

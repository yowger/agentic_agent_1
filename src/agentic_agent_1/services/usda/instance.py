from functools import lru_cache

from agentic_agent_1.config.settings import settings
from agentic_agent_1.services.usda.client import USDAClient

@lru_cache
def get_usda_client() -> USDAClient:
    return USDAClient(api_key=settings.FDC_API_KEY)

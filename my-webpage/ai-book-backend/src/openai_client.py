from openai import OpenAI
from src.config.settings import settings


def get_openai_client():
    """Dependency to get OpenAI client."""
    client = OpenAI(api_key=settings.OPENAI_API_KEY)
    return client
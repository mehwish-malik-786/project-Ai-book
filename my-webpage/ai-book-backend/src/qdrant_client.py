from qdrant_client import QdrantClient
from src.config.settings import settings


def get_qdrant_client():
    """Dependency to get Qdrant client."""
    client = QdrantClient(
        url=settings.QDRANT_HOST,
        api_key=settings.QDRANT_API_KEY,
        # If using local instance, you might use:
        # host="localhost",
        # port=6333,
    )
    return client
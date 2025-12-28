from typing import List
from qdrant_client import QdrantClient
from qdrant_client.http import models
from openai import OpenAI


class EmbeddingService:
    def __init__(self, qdrant_client: QdrantClient, openai_client: OpenAI):
        self.qdrant_client = qdrant_client
        self.openai_client = openai_client

    def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for the given text using OpenAI API."""
        response = self.openai_client.embeddings.create(
            input=text,
            model="text-embedding-ada-002"
        )
        return response.data[0].embedding

    def create_collection(self, collection_name: str):
        """Create a Qdrant collection for storing embeddings."""
        self.qdrant_client.recreate_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE),
        )

    def store_embedding(self, collection_name: str, point_id: str, embedding: List[float], payload: dict = None):
        """Store a single embedding in Qdrant."""
        if payload is None:
            payload = {}
        
        point = models.PointStruct(
            id=point_id,
            vector=embedding,
            payload=payload
        )
        
        self.qdrant_client.upsert(collection_name=collection_name, points=[point])

    def store_embeddings(self, collection_name: str, points: List[models.PointStruct]):
        """Store multiple embeddings in Qdrant."""
        self.qdrant_client.upsert(collection_name=collection_name, points=points)

    def search_similar(self, collection_name: str, query_vector: List[float], top_k: int = 5):
        """Search for similar embeddings in Qdrant."""
        search_result = self.qdrant_client.search(
            collection_name=collection_name,
            query_vector=query_vector,
            limit=top_k,
            with_payload=True
        )
        
        return search_result

    def delete_collection(self, collection_name: str):
        """Delete a Qdrant collection."""
        self.qdrant_client.delete_collection(collection_name=collection_name)

    def get_collection_info(self, collection_name: str):
        """Get information about a Qdrant collection."""
        return self.qdrant_client.get_collection(collection_name=collection_name)
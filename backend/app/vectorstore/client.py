from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
import uuid

from app.core.config import settings

client = QdrantClient(url=settings.VECTOR_DB_URL)

COLLECTION_NAME = "documents"


def create_collection():
    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=384,  # MiniLM embedding size
            distance=Distance.COSINE,
        ),
    )


def add_document(text: str):
    from app.ai.embeddings.embedder import get_embedding

    embedding = get_embedding(text)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={"text": text},
            )
        ],
    )


def search(query: str, top_k: int = 3):
    from app.ai.embeddings.embedder import get_embedding

    query_vector = get_embedding(query)

    results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=top_k,
    )

    return [hit.payload for hit in results]

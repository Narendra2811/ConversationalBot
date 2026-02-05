from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, VectorParams, Distance
from nomic import embed


# Initialize Qdrant (local)
client = QdrantClient(location=":memory:")
# later you can use disk or server

COLLECTION_NAME = "pdf_chunks"


def create_collection(vector_size):

    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
    )


def store_chunks(chunks):

    texts = [chunk["content"] for chunk in chunks]

    # Generate embeddings using Nomic
    embeddings = embed.text(texts=texts, model="nomic-embed-text-v1")["embeddings"]

    vector_size = len(embeddings[0])

    create_collection(vector_size)

    points = []

    for i, (chunk, vector) in enumerate(zip(chunks, embeddings)):

        points.append(
            PointStruct(id=i, vector=vector, payload=chunk)  # metadata stored here
        )

    client.upsert(collection_name=COLLECTION_NAME, points=points)

    return client

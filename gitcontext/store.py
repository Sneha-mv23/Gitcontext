import uuid
import atexit
from dataclasses import asdict

from qdrant_client import QdrantClient, models

from . import config
from .embedder import embed

client = QdrantClient(path=config.QDRANT_DIR)
atexit.register(client.close)

def repo_filter(repo_id):
    return models.Filter(must=[models.FieldCondition(
        key="repo_id", match=models.MatchValue(value=repo_id))])


def index_chunks(repo_id, chunks):
    if not client.collection_exists(config.COLLECTION):
        client.create_collection(
            config.COLLECTION,
            vectors_config=models.VectorParams(
                size=config.VECTOR_SIZE, distance=models.Distance.COSINE),
        )
    # remove this repo's old chunks before adding new ones
    client.delete(config.COLLECTION,
                  points_selector=models.FilterSelector(filter=repo_filter(repo_id)))

    for i in range(0, len(chunks), 32):
        batch = chunks[i:i + 32]
        vectors = embed([f"{c.path}\n{c.text}" for c in batch])
        client.upsert(config.COLLECTION, points=[
            models.PointStruct(
                id=str(uuid.uuid5(uuid.NAMESPACE_URL,
                                  f"{repo_id}/{c.path}/{c.start_line}")),
                vector=v, payload=asdict(c))
            for c, v in zip(batch, vectors)
        ])
        print(f"Indexed {i + len(batch)}/{len(chunks)}")


def search(repo_id, question, limit=5):
    return client.query_points(
        config.COLLECTION, query=embed([question])[0],
        query_filter=repo_filter(repo_id), limit=limit,
    ).points
import uuid
import atexit
from dataclasses import asdict

from qdrant_client import QdrantClient, models

from . import config
from .embedder import embed
from fastembed import SparseTextEmbedding

bm25 = SparseTextEmbedding("Qdrant/bm25")


def to_sparse(e):
    return models.SparseVector(indices=e.indices.tolist(), values=e.values.tolist())

client = QdrantClient(path=config.QDRANT_DIR)
atexit.register(client.close)

def repo_filter(repo_id):
    return models.Filter(must=[models.FieldCondition(
        key="repo_id", match=models.MatchValue(value=repo_id))])


def index_chunks(repo_id, chunks):
    if not client.collection_exists(config.COLLECTION):
        client.create_collection(
            config.COLLECTION,
            vectors_config={"dense": models.VectorParams(
                size=config.VECTOR_SIZE, distance=models.Distance.COSINE)},
            sparse_vectors_config={"bm25": models.SparseVectorParams(
                modifier=models.Modifier.IDF)},
        )

    # remove this repo's old chunks before adding new ones
    client.delete(config.COLLECTION,
                  points_selector=models.FilterSelector(filter=repo_filter(repo_id)))

    for i in range(0, len(chunks), 32):
        batch = chunks[i:i + 32]
        texts = [f"{c.path}\n{c.text}" for c in batch]
        points = [
            models.PointStruct(
                id=str(uuid.uuid5(uuid.NAMESPACE_URL,
                                  f"{repo_id}/{c.path}/{c.start_line}")),
                vector={"dense": d, "bm25": to_sparse(s)},
                payload=asdict(c))
            for c, d, s in zip(batch, embed(texts), bm25.embed(texts))
        ]
        client.upsert(config.COLLECTION, points=points)
        print(f"Indexed {i + len(batch)}/{len(chunks)}")

def search(repo_id, question, limit=5):
    dense = embed([question])[0]
    sparse = to_sparse(next(iter(bm25.query_embed(question))))
    flt = repo_filter(repo_id)
    return client.query_points(
        config.COLLECTION,
        prefetch=[
            models.Prefetch(query=dense, using="dense", filter=flt, limit=20),
            models.Prefetch(query=sparse, using="bm25", filter=flt, limit=20),
        ],
        query=models.FusionQuery(fusion=models.Fusion.RRF),
        limit=limit,
    ).points

from fastembed import TextEmbedding

from .config import EMBED_MODEL

model = TextEmbedding(EMBED_MODEL)


def embed(texts: list[str]) -> list[list[float]]:
    return [vector.tolist() for vector in model.embed(texts, batch_size=4)]
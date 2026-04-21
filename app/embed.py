import hashlib
import math
import os

import requests

DIM = 256


def _local(text):
    vec = [0.0] * DIM
    for tok in text.lower().split():
        h = int(hashlib.md5(tok.encode()).hexdigest(), 16)
        vec[h % DIM] += 1.0
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def embed(texts):
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        return [_local(t) for t in texts]
    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
    resp = requests.post(
        f"{base}/embeddings",
        headers={"Authorization": f"Bearer {key}"},
        json={"model": "text-embedding-3-small", "input": texts},
        timeout=60,
    )
    resp.raise_for_status()
    return [row["embedding"] for row in resp.json()["data"]]


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a)) or 1.0
    nb = math.sqrt(sum(y * y for y in b)) or 1.0
    return dot / (na * nb)

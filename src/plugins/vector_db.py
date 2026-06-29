import math
from typing import Any, Protocol


class VectorDatabase(Protocol):
    def upsert(self, id: str, vector: list[float], metadata: dict[str, Any]) -> None: ...

    def search(
        self, vector: list[float], top_k: int = 10
    ) -> list[dict[str, Any]]: ...

    def delete(self, id: str) -> None: ...


def _cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


class VectorMemoryStore:
    def __init__(self) -> None:
        self._vectors: dict[str, dict[str, Any]] = {}

    def upsert(self, id: str, vector: list[float], metadata: dict[str, Any]) -> None:
        self._vectors[id] = {"vector": vector, "metadata": metadata}

    def search(
        self, vector: list[float], top_k: int = 10
    ) -> list[dict[str, Any]]:
        scored = []
        for vid, vdata in self._vectors.items():
            score = _cosine_similarity(vector, vdata["vector"])
            scored.append(
                {"id": vid, "score": score, "metadata": vdata["metadata"]}
            )
        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]

    def delete(self, id: str) -> None:
        self._vectors.pop(id, None)

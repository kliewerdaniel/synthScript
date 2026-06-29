from __future__ import annotations

from typing import Any

from src.models.graph import GraphNode


class VectorStore:
    def __init__(self, backend: Any = None) -> None:
        self.backend = backend

    def index_node(self, node: GraphNode) -> None:
        ...

    def search(self, query: str, top_k: int = 10) -> list[dict]:
        ...

    def delete(self, node_id: str) -> None:
        ...

import json
import os
from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class GraphDatabase(Protocol):
    def get_node(self, node_id: str) -> dict[str, Any] | None: ...

    def find_nodes(
        self, properties: dict[str, Any] | None = None, labels: list[str] | None = None
    ) -> list[dict[str, Any]]: ...

    def add_node(self, node_id: str, data: dict[str, Any]) -> None: ...

    def update_node(self, node_id: str, data: dict[str, Any]) -> None: ...

    def add_edge(
        self,
        source_id: str,
        target_id: str,
        label: str,
        properties: dict[str, Any] | None = None,
    ) -> None: ...

    def query(self, query: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]: ...


class GraphMemoryStore:
    def __init__(self) -> None:
        self._nodes: dict[str, dict[str, Any]] = {}
        self._edges: list[dict[str, Any]] = []

    def get_node(self, node_id: str) -> dict[str, Any] | None:
        return self._nodes.get(node_id)

    def find_nodes(
        self, properties: dict[str, Any] | None = None, labels: list[str] | None = None
    ) -> list[dict[str, Any]]:
        results = list(self._nodes.values())
        if labels:
            results = [n for n in results if n.get("label") in labels]
        if properties:
            for key, value in properties.items():
                results = [n for n in results if n.get(key) == value]
        return results

    def add_node(self, node_id: str, data: dict[str, Any]) -> None:
        self._nodes[node_id] = {"id": node_id, **data}

    def update_node(self, node_id: str, data: dict[str, Any]) -> None:
        if node_id in self._nodes:
            self._nodes[node_id].update(data)

    def add_edge(
        self,
        source_id: str,
        target_id: str,
        label: str,
        properties: dict[str, Any] | None = None,
    ) -> None:
        self._edges.append(
            {
                "source": source_id,
                "target": target_id,
                "label": label,
                "properties": properties or {},
            }
        )

    def query(self, query: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        raise NotImplementedError("GraphMemoryStore does not support query")


class GraphJSONStore:
    def __init__(self, directory: str = "knowledge/graph") -> None:
        self._directory = directory
        self._nodes_path = os.path.join(directory, "nodes.json")
        self._edges_path = os.path.join(directory, "edges.json")
        os.makedirs(directory, exist_ok=True)
        self._nodes: dict[str, dict[str, Any]] = self._load_json(self._nodes_path)
        self._edges: list[dict[str, Any]] = self._load_json(self._edges_path, default=[])

    def _load_json(self, path: str, default: Any = None) -> Any:
        if os.path.exists(path):
            with open(path, "r") as f:
                return json.load(f)
        return default if default is not None else {}

    def _save_nodes(self) -> None:
        with open(self._nodes_path, "w") as f:
            json.dump(self._nodes, f, indent=2)

    def _save_edges(self) -> None:
        with open(self._edges_path, "w") as f:
            json.dump(self._edges, f, indent=2)

    def get_node(self, node_id: str) -> dict[str, Any] | None:
        return self._nodes.get(node_id)

    def find_nodes(
        self, properties: dict[str, Any] | None = None, labels: list[str] | None = None
    ) -> list[dict[str, Any]]:
        results = list(self._nodes.values())
        if labels:
            results = [n for n in results if n.get("label") in labels]
        if properties:
            for key, value in properties.items():
                results = [n for n in results if n.get(key) == value]
        return results

    def add_node(self, node_id: str, data: dict[str, Any]) -> None:
        self._nodes[node_id] = {"id": node_id, **data}
        self._save_nodes()

    def update_node(self, node_id: str, data: dict[str, Any]) -> None:
        if node_id in self._nodes:
            self._nodes[node_id].update(data)
            self._save_nodes()

    def add_edge(
        self,
        source_id: str,
        target_id: str,
        label: str,
        properties: dict[str, Any] | None = None,
    ) -> None:
        self._edges.append(
            {
                "source": source_id,
                "target": target_id,
                "label": label,
                "properties": properties or {},
            }
        )
        self._save_edges()

    def query(self, query: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        raise NotImplementedError("GraphJSONStore does not support query")

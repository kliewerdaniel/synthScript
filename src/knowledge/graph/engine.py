from __future__ import annotations

import uuid
from collections import deque
from datetime import datetime
from typing import Any

from src.models.enums import EdgeType
from src.models.graph import GraphEdge, GraphNode
from src.plugins.graph_db import GraphDatabase

_EDGE_ID_PREFIX = "_edge:"


def _node_from_dict(data: dict[str, Any]) -> GraphNode:
    from src.models.enums import NodeType

    return GraphNode(
        id=uuid.UUID(data["id"]),
        type=NodeType(data.get("type", "Document")),
        label=data.get("label", ""),
        revision=data.get("revision", 1),
        previous_revision=_parse_uuid(data.get("previous_revision")),
        created_at=_parse_dt(data.get("created_at")),
        updated_at=_parse_dt(data.get("updated_at")),
        deleted_at=_parse_dt(data.get("deleted_at")),
        metadata=data.get("metadata", {}),
        tags=data.get("tags", []),
        properties=data.get("properties", {}),
    )


def _node_to_dict(node: GraphNode) -> dict[str, Any]:
    return {
        "id": str(node.id),
        "type": node.type.value,
        "label": node.label,
        "revision": node.revision,
        "previous_revision": str(node.previous_revision) if node.previous_revision else None,
        "created_at": node.created_at.isoformat(),
        "updated_at": node.updated_at.isoformat(),
        "deleted_at": node.deleted_at.isoformat() if node.deleted_at else None,
        "metadata": node.metadata,
        "tags": node.tags,
        "properties": node.properties,
    }


def _edge_node_id(edge_id: uuid.UUID) -> str:
    return f"{_EDGE_ID_PREFIX}{edge_id}"


def _parse_edge_node_id(node_id: str) -> uuid.UUID | None:
    if node_id.startswith(_EDGE_ID_PREFIX):
        return uuid.UUID(node_id[len(_EDGE_ID_PREFIX):])
    return None


def _edge_from_special_node(data: dict[str, Any]) -> GraphEdge | None:
    parsed_id = _parse_edge_node_id(data.get("id", ""))
    if parsed_id is None:
        return None
    props = data.get("properties", {})
    return GraphEdge(
        id=parsed_id,
        type=EdgeType(props.get("edge_type", "references")),
        source_id=uuid.UUID(props.get("source_id", "00000000-0000-0000-0000-000000000000")),
        target_id=uuid.UUID(props.get("target_id", "00000000-0000-0000-0000-000000000000")),
        weight=props.get("weight", 1.0),
        properties=props.get("properties", {}),
        revision=data.get("revision", 1),
        created_at=_parse_dt(props.get("created_at")),
        deleted_at=_parse_dt(data.get("deleted_at")),
    )


def _edge_to_special_node_data(edge: GraphEdge) -> dict[str, Any]:
    return {
        "source_id": str(edge.source_id),
        "target_id": str(edge.target_id),
        "edge_type": edge.type.value,
        "weight": edge.weight,
        "properties": edge.properties,
        "created_at": edge.created_at.isoformat(),
    }


_CYCLE_TYPES = {EdgeType.DEPENDS_ON, EdgeType.EXTENDS, EdgeType.BLOCKS}


def _parse_dt(value: Any) -> datetime | None:
    if value is None:
        return None
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        return datetime.fromisoformat(value)
    return None


def _parse_uuid(value: Any) -> uuid.UUID | None:
    if value is None:
        return None
    if isinstance(value, uuid.UUID):
        return value
    return uuid.UUID(str(value))


class KnowledgeGraph:
    def __init__(self, store: GraphDatabase) -> None:
        self._store = store

    def get_node(self, id: str) -> GraphNode | None:
        data = self._store.get_node(str(id))
        if data is None or data.get("id", "").startswith(_EDGE_ID_PREFIX):
            return None
        return _node_from_dict(data)

    def get_nodes(self, ids: list[str]) -> list[GraphNode]:
        found: list[GraphNode] = []
        for i in ids:
            n = self.get_node(i)
            if n is not None:
                found.append(n)
        return found

    def find_nodes(
        self, type: str | None = None, filters: dict | None = None
    ) -> list[GraphNode]:
        results = self._store.find_nodes(
            properties=filters or None,
            labels=[type] if type else None,
        )
        return [
            _node_from_dict(r)
            for r in results
            if not r.get("id", "").startswith(_EDGE_ID_PREFIX)
        ]

    def get_edges(
        self, from_id: str, rel_type: str | None = None
    ) -> list[GraphEdge]:
        results = self._store.find_nodes(
            properties={"source_id": str(from_id)}
        )
        edges: list[GraphEdge] = []
        for r in results:
            e = _edge_from_special_node(r)
            if e is not None and (rel_type is None or e.type.value == rel_type):
                edges.append(e)
        return edges

    def get_incoming_edges(
        self, to_id: str, rel_type: str | None = None
    ) -> list[GraphEdge]:
        results = self._store.find_nodes(
            properties={"target_id": str(to_id)}
        )
        edges: list[GraphEdge] = []
        for r in results:
            e = _edge_from_special_node(r)
            if e is not None and (rel_type is None or e.type.value == rel_type):
                edges.append(e)
        return edges

    def traverse(
        self, start_id: str, path_pattern: list[tuple[str, str]]
    ) -> list[GraphNode]:
        current_ids: list[str] = [str(start_id)]
        for rel_type, direction in path_pattern:
            next_ids: list[str] = []
            for cid in current_ids:
                if direction == "outgoing":
                    edges = self.get_edges(cid, rel_type)
                    next_ids.extend(str(e.target_id) for e in edges)
                else:
                    edges = self.get_incoming_edges(cid, rel_type)
                    next_ids.extend(str(e.source_id) for e in edges)
            current_ids = list(dict.fromkeys(next_ids))
            if not current_ids:
                return []
        return self.get_nodes(current_ids)

    def add_node(self, node: GraphNode) -> str:
        node.id = node.id or uuid.uuid4()
        now = datetime.utcnow()
        node.created_at = now
        node.updated_at = now
        data = _node_to_dict(node)
        self._store.add_node(str(node.id), data)
        return str(node.id)

    def update_node(self, id: str, fields: dict) -> str:
        existing = self._store.get_node(str(id))
        if existing is None:
            raise ValueError(f"Node {id} not found")
        fields["revision"] = existing.get("revision", 0) + 1
        fields["previous_revision"] = id
        fields["updated_at"] = datetime.utcnow().isoformat()
        self._store.update_node(str(id), fields)
        return str(id)

    def add_edge(self, edge: GraphEdge) -> str:
        if edge.type in _CYCLE_TYPES and self._would_create_cycle(edge):
            raise ValueError(
                f"Adding edge {edge.source_id} -> {edge.target_id} "
                f"of type {edge.type} would create a cycle"
            )
        existing = self._find_edge_node(
            source_id=str(edge.source_id),
            target_id=str(edge.target_id),
            rel_type=edge.type.value,
        )
        if existing:
            raise ValueError(
                f"Duplicate edge: {edge.source_id} -> {edge.target_id} "
                f"type={edge.type}"
            )
        edge.id = edge.id or uuid.uuid4()
        edge.created_at = datetime.utcnow()
        node_id = _edge_node_id(edge.id)
        data = _edge_to_special_node_data(edge)
        self._store.add_node(node_id, data)
        self._store.add_edge(
            source_id=str(edge.source_id),
            target_id=str(edge.target_id),
            label=edge.type.value,
            properties=edge.properties,
        )
        return str(edge.id)

    def remove_edge(self, id: str) -> None:
        node_id = _edge_node_id(uuid.UUID(id)) if not id.startswith(_EDGE_ID_PREFIX) else id
        existing = self._store.get_node(node_id)
        if existing is None:
            return
        existing["deleted_at"] = datetime.utcnow().isoformat()
        self._store.update_node(node_id, {"deleted_at": existing["deleted_at"]})

    def _find_edge_node(
        self, source_id: str, target_id: str, rel_type: str
    ) -> dict | None:
        results = self._store.find_nodes(
            properties={"source_id": source_id, "target_id": target_id}
        )
        for r in results:
            e = _edge_from_special_node(r)
            if e is not None and e.type.value == rel_type:
                return r
        return None

    def _would_create_cycle(self, edge: GraphEdge) -> bool:
        target_str = str(edge.target_id)
        source_str = str(edge.source_id)
        visited: set[str] = set()
        queue: deque[str] = deque([target_str])
        while queue:
            nid = queue.popleft()
            if nid in visited:
                continue
            visited.add(nid)
            if nid == source_str:
                return True
            for e in self.get_edges(nid, edge.type.value):
                queue.append(str(e.target_id))
        return False

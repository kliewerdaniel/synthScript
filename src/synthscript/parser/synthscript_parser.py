from __future__ import annotations

from datetime import datetime
from typing import Any
from uuid import UUID

from src.models.enums import NodeType
from src.models.graph import GraphEdge, GraphNode
from src.models.synthscript import NodeRef, EdgeRef, SpecBlock, SynthScript
from src.knowledge.graph.engine import KnowledgeGraph


class SynthScriptParser:
    def __init__(self, graph: KnowledgeGraph):
        self.graph = graph

    def parse(self, graph_id: str | None = None) -> SynthScript:
        nodes: list[GraphNode] = self.graph.find_nodes()
        edges: list[GraphEdge] = []
        seen_edge_ids: set[UUID] = set()

        for node in nodes:
            for edge in self.graph.get_edges(node.id):
                if edge.id not in seen_edge_ids:
                    edges.append(edge)
                    seen_edge_ids.add(edge.id)

        if graph_id is not None:
            source_graph_id = UUID(graph_id)
        else:
            source_graph_id = UUID(int=0)

        node_refs = [NodeRef(node_id=n.id, type=n.type.value) for n in nodes]
        edge_refs = [EdgeRef(edge_id=e.id, type=e.type.value) for e in edges]

        blocks: list[SpecBlock] = []
        for node in nodes:
            block_type = self._block_type_for_node(node)
            if block_type is None:
                continue
            block = SpecBlock(
                type=block_type,
                title=node.label,
                body=_format_node_body(node),
                references=[e.id for e in edges if e.source_id == node.id or e.target_id == node.id],
            )
            blocks.append(block)

        return SynthScript(
            source_graph_id=source_graph_id,
            nodes=node_refs,
            edges=edge_refs,
            specifications=blocks,
            metadata={
                "version": "1.0.0",
                "timestamp": datetime.utcnow().isoformat(),
                "graph_id": str(source_graph_id) if graph_id is not None else None,
            },
        )

    @staticmethod
    def _block_type_for_node(node: GraphNode) -> str | None:
        mapping: dict[NodeType, str] = {
            NodeType.SPECIFICATION: "specification",
            NodeType.REQUIREMENT: "requirement",
            NodeType.TASK: "task",
            NodeType.FEATURE: "feature",
        }
        return mapping.get(node.type)


def _format_node_body(node: GraphNode) -> str:
    parts: list[str] = []
    if node.properties:
        for k, v in node.properties.items():
            parts.append(f"{k}: {v}")
    if node.tags:
        parts.append(f"tags: {', '.join(node.tags)}")
    if node.metadata:
        for k, v in node.metadata.items():
            parts.append(f"[{k}]: {v}")
    return "\n".join(parts)

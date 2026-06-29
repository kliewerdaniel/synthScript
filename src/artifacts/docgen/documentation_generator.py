from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from src.knowledge.graph.engine import KnowledgeGraph
from src.models.enums import EdgeType, NodeType
from src.models.graph import GraphNode


class DocumentationGenerator:
    def __init__(self, graph: KnowledgeGraph, output_dir: str = "docs"):
        self.graph = graph
        self.output_dir = output_dir

    def generate_all(self) -> list[str]:
        nodes = self.graph.find_nodes(node_type=NodeType.DOCUMENT)
        created_files: list[str] = []

        for node in nodes:
            file_path = self.generate_document(node)
            created_files.append(file_path)

        index_path = self.generate_index(nodes)
        created_files.append(index_path)

        return created_files

    def generate_document(self, node: GraphNode) -> str:
        content = self._node_to_markdown(node)
        doc_path = os.path.join(self.output_dir, f"{node.label.lower().replace(' ', '_')}.md")
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        with open(doc_path, "w") as f:
            f.write(content)
        return os.path.abspath(doc_path)

    def generate_index(self, nodes: list[GraphNode]) -> str:
        lines: list[str] = [
            "# Documentation Index",
            "",
            f"Total documents: {len(nodes)}",
            "",
        ]

        for node in sorted(nodes, key=lambda n: n.label.lower()):
            doc_name = f"{node.label.lower().replace(' ', '_')}.md"
            lines.append(f"- [{node.label}]({doc_name})")

        lines.append("")

        index_path = os.path.join(self.output_dir, "README.md")
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        with open(index_path, "w") as f:
            f.write("\n".join(lines))
        return os.path.abspath(index_path)

    def _node_to_markdown(self, node: GraphNode) -> str:
        lines: list[str] = [
            f"# {node.label}",
            "",
            f"**Type:** {node.type.value}",
            f"**ID:** `{node.id}`",
            f"**Revision:** {node.revision}",
            "",
        ]

        content: str = node.properties.get("content", "")
        if content:
            lines.append(content)
            lines.append("")

        properties = {k: v for k, v in node.properties.items() if k != "content"}
        if properties:
            lines.append("## Properties")
            lines.append("")
            for key, value in properties.items():
                lines.append(f"- **{key}:** {value}")
            lines.append("")

        if node.tags:
            lines.append("**Tags:** " + ", ".join(node.tags))
            lines.append("")

        cross_refs = self._build_cross_references(node)
        if cross_refs:
            lines.append("## References")
            lines.append("")
            for ref in cross_refs:
                lines.append(f"- {ref}")
            lines.append("")

        return "\n".join(lines)

    def _build_cross_references(self, node: GraphNode) -> list[str]:
        refs: list[str] = []

        try:
            edges = self.graph.get_edges(node.id)
        except Exception:
            return refs

        for edge in edges:
            if edge.type == EdgeType.REFERENCES:
                if edge.source_id == node.id:
                    refs.append(f"→ `{edge.target_id}` (references)")
                else:
                    refs.append(f"← `{edge.source_id}` (referenced by)")
            elif edge.type == EdgeType.GENERATED_FROM:
                refs.append(f"← `{edge.source_id}` (generated from)")
            elif edge.type == EdgeType.DEPENDS_ON:
                if edge.source_id == node.id:
                    refs.append(f"→ `{edge.target_id}` (depends on)")
                else:
                    refs.append(f"← `{edge.source_id}` (depended on by)")
            elif edge.type == EdgeType.CONTAINS:
                if edge.source_id == node.id:
                    refs.append(f"→ `{edge.target_id}` (contains)")
                else:
                    refs.append(f"← `{edge.source_id}` (contained by)")
            elif edge.type == EdgeType.UPDATES:
                if edge.source_id == node.id:
                    refs.append(f"→ `{edge.target_id}` (updates)")
                else:
                    refs.append(f"← `{edge.source_id}` (updated by)")
            elif edge.type == EdgeType.IMPLEMENTS:
                if edge.source_id == node.id:
                    refs.append(f"→ `{edge.target_id}` (implements)")
                else:
                    refs.append(f"← `{edge.source_id}` (implemented by)")
            else:
                if edge.source_id == node.id:
                    refs.append(f"→ `{edge.target_id}` ({edge.type.value})")
                else:
                    refs.append(f"← `{edge.source_id}` ({edge.type.value})")

        return refs

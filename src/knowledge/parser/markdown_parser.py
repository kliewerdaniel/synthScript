from __future__ import annotations

import hashlib
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Any
from uuid import UUID, uuid4

from src.models.enums import DocStatus, NodeType
from src.models.graph import GraphNode


def _parse_frontmatter(content: str) -> dict[str, Any]:
    try:
        import frontmatter as fm_lib

        post = fm_lib.loads(content)
        if hasattr(post, "metadata") and post.metadata:
            return dict(post.metadata)
    except ImportError:
        pass
    except Exception:
        pass

    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if match:
        raw = match.group(1)
        result: dict[str, Any] = {}
        for line in raw.strip().splitlines():
            if ":" in line:
                key, _, val = line.partition(":")
                key = key.strip()
                val = val.strip().strip("\"'")
                result[key] = val
        return result
    return {}


def _strip_frontmatter(content: str) -> str:
    return re.sub(r"^---\s*\n.*?\n---\s*\n", "", content, count=1, flags=re.DOTALL)


def _content_hash(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$", re.MULTILINE)
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_CODE_BLOCK_RE = re.compile(r"```(\w*)\n(.*?)```", re.DOTALL)


class MarkdownParser:
    def parse_file(self, file_path: str) -> list[GraphNode]:
        path = Path(file_path)
        content = path.read_text(encoding="utf-8")
        return self.parse_content(content, file_path)

    def parse_directory(self, dir_path: str) -> list[GraphNode]:
        root = Path(dir_path)
        all_nodes: list[GraphNode] = []
        for md_file in sorted(root.rglob("*.md")):
            all_nodes.extend(self.parse_file(str(md_file)))
        return all_nodes

    def parse_content(self, content: str, file_path: str) -> list[GraphNode]:
        nodes: list[GraphNode] = []
        frontmatter = _parse_frontmatter(content)
        body = _strip_frontmatter(content)
        code_blocks = _CODE_BLOCK_RE.findall(body)
        links = _LINK_RE.findall(body)

        doc_node = self._build_document_node(
            content=content,
            file_path=file_path,
            frontmatter=frontmatter,
            code_blocks=code_blocks,
            links=links,
        )
        nodes.append(doc_node)

        heading_nodes = self._build_heading_nodes(body, file_path)
        nodes.extend(heading_nodes)

        for link_text, link_target in links:
            if link_target.endswith(".md"):
                link_node = GraphNode(
                    id=uuid4(),
                    type=NodeType.DOCUMENT,
                    label=link_text,
                    revision=1,
                    created_at=datetime.utcnow(),
                    updated_at=datetime.utcnow(),
                    properties={
                        "file_path": str(Path(file_path).parent / link_target),
                        "link_text": link_text,
                        "link_target": link_target,
                    },
                    metadata={"reference": True},
                )
                nodes.append(link_node)

        return nodes

    def _build_document_node(
        self,
        content: str,
        file_path: str,
        frontmatter: dict[str, Any],
        code_blocks: list[tuple[str, str]],
        links: list[tuple[str, str]],
    ) -> GraphNode:
        lines = content.strip().splitlines()
        title = ""
        for line in lines:
            if line.startswith("# "):
                title = line[2:].strip()
                break
        title = title or Path(file_path).stem

        status_str = frontmatter.pop("status", "draft")
        try:
            status = DocStatus(status_str)
        except ValueError:
            status = DocStatus.DRAFT

        properties: dict[str, Any] = {
            "title": title,
            "file_path": file_path,
            "content_hash": _content_hash(content),
            "mime_type": "text/markdown",
            "size_bytes": len(content.encode("utf-8")),
            "status": status.value,
        }
        if frontmatter:
            properties["frontmatter"] = frontmatter
        if code_blocks:
            properties["code_blocks"] = [
                {"language": lang, "content": code} for lang, code in code_blocks
            ]
        if links:
            properties["internal_links"] = [
                {"text": text, "target": target} for text, target in links
            ]

        return GraphNode(
            id=uuid4(),
            type=NodeType.DOCUMENT,
            label=title,
            revision=1,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            properties=properties,
        )

    def _build_heading_nodes(self, body: str, file_path: str) -> list[GraphNode]:
        nodes: list[GraphNode] = []
        headings = _HEADING_RE.findall(body)
        for level_str, heading_text in headings:
            level = len(level_str)
            node = GraphNode(
                id=uuid4(),
                type=NodeType.DOCUMENT,
                label=heading_text.strip(),
                revision=1,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow(),
                properties={
                    "file_path": file_path,
                    "heading_level": level,
                    "title": heading_text.strip(),
                },
            )
            nodes.append(node)
        return nodes

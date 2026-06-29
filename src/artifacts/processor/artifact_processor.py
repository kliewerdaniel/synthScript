from __future__ import annotations

import hashlib
import os
import uuid
from pathlib import Path

from src.events import EVENT_ARTIFACT_PRODUCED
from src.events.bus import EventBus
from src.knowledge.graph.engine import KnowledgeGraph
from src.models.artifact import Artifact
from src.models.task import Task


RECOGNIZED_FORMATS: dict[str, str] = {
    ".md": "markdown",
    ".json": "json",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".py": "python",
    ".ts": "typescript",
    ".js": "javascript",
    ".html": "html",
    ".css": "css",
    ".txt": "text",
    ".csv": "csv",
    ".xml": "xml",
    ".toml": "toml",
    ".cfg": "config",
    ".ini": "config",
    ".sh": "shell",
    ".sql": "sql",
    ".rs": "rust",
    ".go": "go",
    ".java": "java",
    ".kt": "kotlin",
    ".swift": "swift",
    ".rb": "ruby",
    ".php": "php",
    ".r": "r",
}


class ArtifactProcessor:
    def __init__(self, graph: KnowledgeGraph, event_bus: EventBus, output_dir: str = "."):
        self.graph = graph
        self.event_bus = event_bus
        self.output_dir = output_dir

    def process(self, task: Task, execution_result: dict) -> Artifact | None:
        artifacts_raw = execution_result.get("artifacts") or []
        for entry in artifacts_raw:
            file_path: str = entry.get("file_path", "")
            content: str = entry.get("content", "")
            if not file_path or not content:
                continue

            content_hash = self._compute_hash(content)
            detected_format = self._detect_format(file_path)

            artifact = Artifact(
                id=uuid.uuid4(),
                task_id=task.id,
                file_path=file_path,
                format=detected_format or entry.get("format", ""),
                content=content,
                hash=content_hash,
                metadata=entry.get("metadata", {}),
            )

            if not self.validate(artifact):
                continue

            self.store(artifact)

            self.event_bus.publish(
                EVENT_ARTIFACT_PRODUCED,
                payload={
                    "artifact_id": str(artifact.id),
                    "task_id": str(task.id),
                    "file_path": artifact.file_path,
                    "format": artifact.format,
                    "hash": artifact.hash,
                },
                producer="artifact_processor",
            )

            return artifact

        return None

    def validate(self, artifact: Artifact) -> bool:
        if not artifact.content or not artifact.content.strip():
            return False
        if not artifact.format:
            return False
        return True

    def store(self, artifact: Artifact) -> str:
        full_path = os.path.join(self.output_dir, artifact.file_path)
        Path(full_path).parent.mkdir(parents=True, exist_ok=True)
        with open(full_path, "w") as f:
            f.write(artifact.content)
        return os.path.abspath(full_path)

    def _compute_hash(self, content: str) -> str:
        return hashlib.sha256(content.encode("utf-8")).hexdigest()

    def _detect_format(self, file_path: str) -> str:
        ext = os.path.splitext(file_path)[1].lower()
        return RECOGNIZED_FORMATS.get(ext, "")

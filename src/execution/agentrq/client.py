from __future__ import annotations

import json
from typing import Any
from uuid import UUID

import httpx

from src.models.artifact import Artifact
from src.models.task import Task
from src.models.workspace import Workspace


class AgentRQClient:
    def __init__(self, base_url: str = "http://localhost:8000", api_key: str | None = None):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.headers: dict[str, str] = {}
        self._queue: list[dict[str, Any]] = []
        if api_key:
            self.headers["Authorization"] = f"Bearer {api_key}"

    def _request(self, method: str, path: str, **kwargs: Any) -> dict[str, Any] | None:
        url = f"{self.base_url}{path}"
        kwargs.setdefault("headers", {}).update(self.headers)
        try:
            with httpx.Client(timeout=30.0) as client:
                response = client.request(method, url, **kwargs)
                response.raise_for_status()
                return response.json()
        except (httpx.HTTPError, httpx.TimeoutException, httpx.ConnectError) as exc:
            return None

    def create_workspace(self, workspace: Workspace) -> dict[str, Any]:
        payload = {
            "id": str(workspace.id),
            "name": workspace.name,
            "description": workspace.description,
            "graph_id": str(workspace.graph_id) if isinstance(workspace.graph_id, UUID) else workspace.graph_id,
            "config": workspace.config,
            "status": workspace.status.value if hasattr(workspace.status, "value") else workspace.status,
        }
        result = self._request("POST", "/workspaces", json=payload)
        if result is not None:
            return result
        fallback = {
            "id": str(workspace.id),
            "name": workspace.name,
            "status": "queued",
            "detail": "queued locally — AgentRQ unreachable",
        }
        self._queue.append({"action": "create_workspace", "payload": payload})
        return fallback

    def submit_task(self, task: Task, workspace_id: str) -> dict[str, Any]:
        payload = {
            "task_id": str(task.id),
            "workspace_id": workspace_id,
            "title": task.title,
            "description": task.description,
            "type": task.type.value if hasattr(task.type, "value") else str(task.type),
            "priority": task.priority,
            "assignee": str(task.assignee) if task.assignee else None,
        }
        result = self._request("POST", "/tasks", json=payload)
        if result is not None:
            return result
        fallback = {
            "task_id": str(task.id),
            "workspace_id": workspace_id,
            "status": "queued",
            "detail": "queued locally — AgentRQ unreachable",
        }
        self._queue.append({"action": "submit_task", "payload": payload})
        return fallback

    def get_task_status(self, task_id: str) -> dict[str, Any]:
        result = self._request("GET", f"/tasks/{task_id}")
        if result is not None:
            return result
        return {"task_id": task_id, "status": "unknown", "detail": "AgentRQ unreachable"}

    def get_agent_status(self, agent_id: str) -> dict[str, Any]:
        result = self._request("GET", f"/agents/{agent_id}")
        if result is not None:
            return result
        return {"agent_id": agent_id, "status": "offline", "detail": "AgentRQ unreachable"}

    def list_available_agents(self, capability: str | None = None) -> list[dict[str, Any]]:
        params = {}
        if capability:
            params["capability"] = capability
        result = self._request("GET", "/agents", params=params)
        if result is not None:
            agents = result if isinstance(result, list) else result.get("agents", [])
            return agents
        return []

    def flush_local_queue(self) -> list[dict[str, Any]]:
        items = list(self._queue)
        self._queue.clear()
        return items

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from uuid import UUID

from src.events import EVENT_TASK_EXECUTED
from src.events.bus import EventBus
from src.execution.agentrq.client import AgentRQClient
from src.models.enums import AgentStatus, TaskType, TaskState
from src.models.task import Task

_TASK_TYPE_CAPABILITY_MAP: dict[TaskType, str] = {
    TaskType.FEATURE: "implementation",
    TaskType.BUGFIX: "implementation",
    TaskType.RESEARCH: "research",
    TaskType.DOCUMENTATION: "documentation",
    TaskType.REVIEW: "review",
    TaskType.CHORE: "chore",
}


class AgentManager:
    def __init__(self, client: AgentRQClient, event_bus: EventBus):
        self.client = client
        self.event_bus = event_bus
        self._agents: dict[str, dict[str, Any]] = {}
        self._task_assignments: dict[str, str] = {}

    def register_agent(
        self,
        agent_id: str,
        persona: str,
        capabilities: list[str],
        provider: str = "ollama",
        model: str = "llama3",
    ) -> None:
        self._agents[agent_id] = {
            "agent_id": agent_id,
            "persona": persona,
            "capabilities": capabilities,
            "provider": provider,
            "model": model,
            "status": AgentStatus.IDLE,
        }

    def route_task(self, task: Task) -> str | None:
        required = _TASK_TYPE_CAPABILITY_MAP.get(task.type)
        if required is None:
            return None
        for agent_id, info in self._agents.items():
            if info["status"] == AgentStatus.IDLE and required in info.get("capabilities", []):
                self._agents[agent_id]["status"] = AgentStatus.BUSY
                self._task_assignments[str(task.id)] = agent_id
                return agent_id
        return None

    def execute_task(self, task: Task, agent_id: str) -> dict[str, Any] | None:
        agent = self._agents.get(agent_id)
        if agent is None:
            return None

        task.status = TaskState.IN_PROGRESS

        artifact = {
            "id": "simulated",
            "task_id": str(task.id),
            "agent_id": agent_id,
            "persona": agent.get("persona", ""),
            "model": agent.get("model", ""),
            "capability": _TASK_TYPE_CAPABILITY_MAP.get(task.type, "unknown"),
            "content": f"[simulated] {agent['persona']} ({agent['model']}) would produce output for: {task.title}",
            "format": "text",
            "file_path": f".artifacts/{task.id}/output.md",
            "metadata": {
                "simulated": True,
                "task_title": task.title,
                "task_type": task.type.value if hasattr(task.type, "value") else str(task.type),
            },
            "created_at": datetime.now(timezone.utc).isoformat(),
        }

        agent["status"] = AgentStatus.IDLE

        result: dict[str, Any] = {
            "artifacts": [artifact],
            "execution_log": f"Task {task.id} executed by agent {agent_id} ({agent['persona']})",
        }

        self.event_bus.publish(EVENT_TASK_EXECUTED, payload={
            "task_id": str(task.id),
            "agent_id": agent_id,
            "result": result,
        })

        return result

    def get_agent_status(self, agent_id: str) -> AgentStatus:
        local = self._agents.get(agent_id)
        if local is not None:
            return local.get("status", AgentStatus.OFFLINE)
        remote = self.client.get_agent_status(agent_id)
        if remote and remote.get("status") in ("idle", "busy", "offline", "error"):
            return AgentStatus(remote["status"])
        return AgentStatus.OFFLINE

    def list_agents(self) -> dict[str, dict[str, Any]]:
        return dict(self._agents)

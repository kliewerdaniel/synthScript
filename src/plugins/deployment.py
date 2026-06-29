import os
import shutil
from typing import Any, Protocol


class DeploymentTarget(Protocol):
    def deploy(
        self,
        artifacts: list[str],
        environment: str,
        config: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...


class DeployLocal:
    def deploy(
        self,
        artifacts: list[str],
        environment: str,
        config: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        config = config or {}
        output_dir = config.get("output_dir", f"deploy/{environment}")
        os.makedirs(output_dir, exist_ok=True)
        deployed: list[str] = []
        for artifact in artifacts:
            if os.path.exists(artifact):
                dest = os.path.join(output_dir, os.path.basename(artifact))
                shutil.copy2(artifact, dest)
                deployed.append(dest)
        return {"environment": environment, "deployed_to": output_dir, "artifacts": deployed}

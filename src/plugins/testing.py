from typing import Any, Protocol


class TestingFramework(Protocol):
    def run(self, paths: list[str], config: dict[str, Any] | None = None) -> dict[str, Any]: ...

from typing import Protocol, runtime_checkable


@runtime_checkable
class Plugin(Protocol):
    name: str
    version: str

    def initialize(self, config: dict) -> None: ...

    def health(self) -> dict: ...

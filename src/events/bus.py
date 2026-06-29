import asyncio
import threading
from datetime import datetime, timezone
from typing import Any, Callable


class EventBus:
    _instance: "EventBus | None" = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> "EventBus":
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._subscribers: dict[str, list[Callable[..., Any]]] = {}
                    cls._instance._sub_lock = threading.Lock()
                    cls._instance._loop: asyncio.AbstractEventLoop | None = None
        return cls._instance

    def _get_loop(self) -> asyncio.AbstractEventLoop:
        if self._loop is None or self._loop.is_closed():
            try:
                self._loop = asyncio.get_running_loop()
            except RuntimeError:
                self._loop = asyncio.new_event_loop()
        return self._loop

    def subscribe(self, event_type: str, handler: Callable[..., Any]) -> None:
        with self._sub_lock:
            if event_type not in self._subscribers:
                self._subscribers[event_type] = []
            self._subscribers[event_type].append(handler)

    def unsubscribe(self, event_type: str, handler: Callable[..., Any]) -> None:
        with self._sub_lock:
            handlers = self._subscribers.get(event_type)
            if handlers:
                try:
                    handlers.remove(handler)
                except ValueError:
                    pass

    def publish(
        self,
        event_type: str,
        payload: dict[str, Any] | None = None,
        producer: str = "cli",
    ) -> None:
        envelope = {
            "event_type": event_type,
            "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "producer": producer,
            "payload": payload or {},
        }
        with self._sub_lock:
            handlers = list(self._subscribers.get(event_type, []))
            wildcard_handlers = list(self._subscribers.get("*", []))

        for handler in handlers + wildcard_handlers:
            if asyncio.iscoroutinefunction(handler):
                loop = self._get_loop()
                asyncio.run_coroutine_threadsafe(handler(envelope), loop)
            else:
                handler(envelope)

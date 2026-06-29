from typing import Any

from src.plugins.base import Plugin


class PluginRegistry:
    _instance: "PluginRegistry | None" = None

    def __new__(cls) -> "PluginRegistry":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._plugins: dict[str, list[Plugin]] = {}
        return cls._instance

    def register(self, extension_point: str, plugin: Plugin) -> None:
        if extension_point not in self._plugins:
            self._plugins[extension_point] = []
        self._plugins[extension_point].append(plugin)

    def get(self, extension_point: str, name: str) -> Plugin | None:
        plugins = self._plugins.get(extension_point, [])
        for plugin in plugins:
            if plugin.name == name:
                return plugin
        return None

    def list(self, extension_point: str) -> list[Plugin]:
        return list(self._plugins.get(extension_point, []))

    def load_from_config(self, config: dict[str, Any]) -> None:
        plugins_config = config.get("plugins", [])
        for entry in plugins_config:
            extension_point = entry.get("extension_point")
            module_path = entry.get("module")
            plugin_name = entry.get("name")
            plugin_config = entry.get("config", {})

            if not extension_point or not module_path or not plugin_name:
                continue

            try:
                mod = __import__(module_path, fromlist=[plugin_name])
                cls = getattr(mod, plugin_name)
                instance: Plugin = cls(**plugin_config.get("init", {}))
                if plugin_config.get("initialize", True):
                    instance.initialize(plugin_config.get("settings", {}))
                self.register(extension_point, instance)
            except (ImportError, AttributeError, TypeError) as e:
                import logging

                logging.warning(
                    "Failed to load plugin %s for %s: %s",
                    plugin_name,
                    extension_point,
                    e,
                )

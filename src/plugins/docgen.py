import os
from typing import Any, Protocol


class DocGenerator(Protocol):
    def generate(
        self, source: str, output_dir: str, config: dict[str, Any] | None = None
    ) -> list[str]: ...


class DocGenMarkdown:
    def generate(
        self, source: str, output_dir: str, config: dict[str, Any] | None = None
    ) -> list[str]:
        config = config or {}
        os.makedirs(output_dir, exist_ok=True)
        generated: list[str] = []

        if os.path.isfile(source):
            files_to_process = [source]
        elif os.path.isdir(source):
            files_to_process = []
            for root, _dirs, files in os.walk(source):
                for f in files:
                    files_to_process.append(os.path.join(root, f))
        else:
            return generated

        for filepath in files_to_process:
            rel = os.path.relpath(filepath, source if os.path.isdir(source) else os.path.dirname(source))
            out_name = os.path.splitext(rel)[0] + ".md"
            out_path = os.path.join(output_dir, out_name)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)

            with open(filepath, "r") as f:
                content = f.read()

            lines = content.splitlines()
            md = [f"# {os.path.basename(filepath)}", "", "```", *lines, "```", ""]

            with open(out_path, "w") as f:
                f.write("\n".join(md))

            generated.append(out_path)

        return generated

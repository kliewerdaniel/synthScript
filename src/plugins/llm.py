import json
import urllib.request
from typing import Any, Iterator, Protocol


class LLMProvider(Protocol):
    def complete(self, prompt: str, model: str, **kwargs: Any) -> str: ...

    def complete_stream(
        self, prompt: str, model: str, **kwargs: Any
    ) -> Iterator[str]: ...


class OllamaProvider:
    def __init__(self, base_url: str = "http://localhost:11434") -> None:
        self.base_url = base_url.rstrip("/")

    def complete(self, prompt: str, model: str, **kwargs: Any) -> str:
        payload = {"model": model, "prompt": prompt, "stream": False, **kwargs}
        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            f"{self.base_url}/api/generate",
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req) as resp:
            result = json.loads(resp.read().decode())
        return result.get("response", "")

    def complete_stream(
        self, prompt: str, model: str, **kwargs: Any
    ) -> Iterator[str]:
        payload = {"model": model, "prompt": prompt, "stream": True, **kwargs}
        data = json.dumps(payload).encode()
        req = urllib.request.Request(
            f"{self.base_url}/api/generate",
            data=data,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req) as resp:
            for line in resp:
                chunk = json.loads(line.decode())
                token = chunk.get("response", "")
                if token:
                    yield token


class OpenAIProvider:
    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        try:
            import openai
        except ImportError:
            raise ImportError("openai package is required for OpenAIProvider")
        self._client = openai.OpenAI(api_key=api_key, base_url=base_url)

    def complete(self, prompt: str, model: str, **kwargs: Any) -> str:
        response = self._client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            **kwargs,
        )
        return response.choices[0].message.content or ""

    def complete_stream(
        self, prompt: str, model: str, **kwargs: Any
    ) -> Iterator[str]:
        stream = self._client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            stream=True,
            **kwargs,
        )
        for chunk in stream:
            delta = chunk.choices[0].delta if chunk.choices else None
            if delta and delta.content:
                yield delta.content


class AnthropicProvider:
    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        try:
            import anthropic
        except ImportError:
            raise ImportError("anthropic package is required for AnthropicProvider")
        kwargs: dict[str, Any] = {}
        if base_url:
            kwargs["base_url"] = base_url
        self._client = anthropic.Anthropic(api_key=api_key, **kwargs)

    def complete(self, prompt: str, model: str, **kwargs: Any) -> str:
        message = self._client.messages.create(
            model=model,
            max_tokens=kwargs.pop("max_tokens", 1024),
            messages=[{"role": "user", "content": prompt}],
            **kwargs,
        )
        return message.content[0].text

    def complete_stream(
        self, prompt: str, model: str, **kwargs: Any
    ) -> Iterator[str]:
        with self._client.messages.stream(
            model=model,
            max_tokens=kwargs.pop("max_tokens", 1024),
            messages=[{"role": "user", "content": prompt}],
            **kwargs,
        ) as stream:
            for text in stream.text_stream:
                yield text

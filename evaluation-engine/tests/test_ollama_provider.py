import json

import pytest

from hahakaar import providers


def test_ollama_provider_uses_configurable_model_and_returns_runtime_metadata(monkeypatch):
    captured = {}

    def fake_post(url, headers, payload, timeout=90):
        captured.update(url=url, headers=headers, payload=payload, timeout=timeout)
        return {
            "model": "llama3.2:1b",
            "created_at": "2026-12-29T00:00:00Z",
            "message": {"role": "assistant", "content": "The colour cannot be determined."},
            "done": True,
            "done_reason": "stop",
            "total_duration": 123,
            "prompt_eval_count": 30,
            "eval_count": 12,
        }

    monkeypatch.setattr(providers, "_post", fake_post)
    monkeypatch.setenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434/")
    monkeypatch.setenv("OLLAMA_TIMEOUT_SECONDS", "180")

    model, response, metadata = providers.generate_with_metadata(
        "ollama", "What colour is the ball?", "llama3.2:1b"
    )

    assert model == "llama3.2:1b"
    assert response == "The colour cannot be determined."
    assert captured["url"] == "http://127.0.0.1:11434/api/chat"
    assert captured["headers"] == {}
    assert captured["payload"]["model"] == "llama3.2:1b"
    assert captured["payload"]["stream"] is False
    assert captured["payload"]["messages"][0]["content"] == "What colour is the ball?"
    assert captured["timeout"] == 180
    assert metadata["done"] is True
    assert metadata["eval_count"] == 12


def test_ollama_model_can_be_selected_from_environment(monkeypatch):
    monkeypatch.setenv("OLLAMA_MODEL", "gemma4:12b")
    monkeypatch.setattr(providers, "_post", lambda *args, **kwargs: {
        "message": {"content": "A response."}
    })
    model, response, _ = providers.generate_with_metadata("ollama", "Prompt")
    assert model == "gemma4:12b"
    assert response == "A response."


def test_ollama_requires_explicit_model_when_no_default(monkeypatch):
    monkeypatch.delenv("OLLAMA_MODEL", raising=False)
    with pytest.raises(providers.ProviderError, match="Select an Ollama model"):
        providers.generate_with_metadata("ollama", "Prompt")


def test_ollama_rejects_invalid_timeout(monkeypatch):
    monkeypatch.setenv("OLLAMA_TIMEOUT_SECONDS", "not-a-number")
    with pytest.raises(providers.ProviderError, match="must be a number"):
        providers.generate_with_metadata("ollama", "Prompt", "llama3.2:1b")


def test_ollama_rejects_response_without_message_content(monkeypatch):
    monkeypatch.setattr(providers, "_post", lambda *args, **kwargs: {"done": True})
    with pytest.raises(providers.ProviderError, match="did not contain message content"):
        providers.generate_with_metadata("ollama", "Prompt", "llama3.2:1b")

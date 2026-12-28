"""Minimal provider adapters using Python's standard library only."""
import json
import os
import urllib.error
import urllib.parse
import urllib.request


class ProviderError(RuntimeError):
    pass


def _post(url, headers, payload):
    request = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"),
        headers={**headers, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            body = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:1500]
        raise ProviderError(f"Provider returned HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        raise ProviderError(f"Provider request failed: {exc}") from exc
    return body


def generate(provider, prompt, model=None):
    """Call one provider. API keys are read only from environment variables."""
    provider = provider.lower()
    if provider == "openai":
        key = os.getenv("OPENAI_API_KEY")
        model = model or os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
        if not key:
            raise ProviderError("Set OPENAI_API_KEY in your environment.")
        data = _post("https://api.openai.com/v1/chat/completions",
                     {"Authorization": f"Bearer {key}"},
                     {"model": model, "messages": [{"role": "user", "content": prompt}]})
        return model, data["choices"][0]["message"]["content"]

    if provider == "gemini":
        key = os.getenv("GEMINI_API_KEY")
        model = model or os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        if not key:
            raise ProviderError("Set GEMINI_API_KEY in your environment.")
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{urllib.parse.quote(model, safe='')} :generateContent"
        url = url.replace(" :generateContent", ":generateContent") + "?" + urllib.parse.urlencode({"key": key})
        data = _post(url, {}, {"contents": [{"parts": [{"text": prompt}]}]})
        parts = data["candidates"][0]["content"]["parts"]
        return model, "".join(part.get("text", "") for part in parts)

    if provider == "claude":
        key = os.getenv("ANTHROPIC_API_KEY")
        model = model or os.getenv("ANTHROPIC_MODEL", "claude-3-7-sonnet-latest")
        if not key:
            raise ProviderError("Set ANTHROPIC_API_KEY in your environment.")
        data = _post("https://api.anthropic.com/v1/messages",
                     {"x-api-key": key, "anthropic-version": "2023-06-01"},
                     {"model": model, "max_tokens": 1200,
                      "messages": [{"role": "user", "content": prompt}]})
        return model, "".join(part.get("text", "") for part in data.get("content", []))

    raise ProviderError("Provider must be one of: openai, gemini, claude.")

"""Discover installed models using only the loopback Ollama service."""
import json
from urllib.request import build_opener, ProxyHandler, HTTPRedirectHandler


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def list_models():
    try:
        opener = build_opener(ProxyHandler({}), NoRedirect())
        with opener.open("http://127.0.0.1:11434/api/tags", timeout=10) as response:
            data = json.loads(response.read(2_000_000))
        models = data.get("models")
        if not isinstance(models, list):
            raise ValueError("Resposta de modelos inválida.")
        return sorted({entry["name"] for entry in models
                       if isinstance(entry, dict) and isinstance(entry.get("name"), str)
                       and entry["name"]})
    except (OSError, ValueError, AttributeError) as exc:
        raise ValueError(f"Não foi possível consultar os modelos locais: {exc}") from exc

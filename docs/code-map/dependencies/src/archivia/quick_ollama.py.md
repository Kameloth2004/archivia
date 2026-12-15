# src/archivia/quick_ollama.py

## Símbolos

- src/archivia/quick_ollama.py [src/archivia/quick_ollama.py:L1-L24]
- src/archivia/quick_ollama.py#NoRedirect [src/archivia/quick_ollama.py:L6-L8]
- src/archivia/quick_ollama.py#NoRedirect.redirect_request [src/archivia/quick_ollama.py:L7-L8]
- src/archivia/quick_ollama.py#list_models [src/archivia/quick_ollama.py:L11-L23]

## Relações de saída

- src/archivia/quick_ollama.py [src/archivia/quick_ollama.py:L1-L24] --contains (extracted)--> src/archivia/quick_ollama.py#NoRedirect [src/archivia/quick_ollama.py:L6-L8]
- src/archivia/quick_ollama.py [src/archivia/quick_ollama.py:L1-L24] --contains (extracted)--> src/archivia/quick_ollama.py#list_models [src/archivia/quick_ollama.py:L11-L23]
- src/archivia/quick_ollama.py [src/archivia/quick_ollama.py:L1-L24] --imports (extracted)--> json [referência não resolvida]
- src/archivia/quick_ollama.py [src/archivia/quick_ollama.py:L1-L24] --imports (extracted)--> urllib.request [referência não resolvida]
- src/archivia/quick_ollama.py#NoRedirect [src/archivia/quick_ollama.py:L6-L8] --contains (extracted)--> src/archivia/quick_ollama.py#NoRedirect.redirect_request [src/archivia/quick_ollama.py:L7-L8]
- src/archivia/quick_ollama.py#NoRedirect [src/archivia/quick_ollama.py:L6-L8] --extends (inferred)--> HTTPRedirectHandler [referência não resolvida]
- src/archivia/quick_ollama.py#list_models [src/archivia/quick_ollama.py:L11-L23] --calls (extracted)--> src/archivia/quick_ollama.py#NoRedirect [src/archivia/quick_ollama.py:L6-L8]

## Relações de entrada

- src/archivia/quick_ollama.py [src/archivia/quick_ollama.py:L1-L24] --contains (extracted)--> src/archivia/quick_ollama.py#NoRedirect [src/archivia/quick_ollama.py:L6-L8]
- src/archivia/quick_ollama.py [src/archivia/quick_ollama.py:L1-L24] --contains (extracted)--> src/archivia/quick_ollama.py#list_models [src/archivia/quick_ollama.py:L11-L23]
- src/archivia/quick_ollama.py#NoRedirect [src/archivia/quick_ollama.py:L6-L8] --contains (extracted)--> src/archivia/quick_ollama.py#NoRedirect.redirect_request [src/archivia/quick_ollama.py:L7-L8]
- src/archivia/quick_ollama.py#list_models [src/archivia/quick_ollama.py:L11-L23] --calls (extracted)--> src/archivia/quick_ollama.py#NoRedirect [src/archivia/quick_ollama.py:L6-L8]

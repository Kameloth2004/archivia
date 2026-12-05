# src/archivia/restoration_session.py

- RestorationSession · class · L4-L64 — class RestorationSession
- __init__ · method · L5-L13 — def __init__(self, original, *, max_steps=8)
- current · method · L16-L17 — def current(self)
- can_undo · method · L20-L21 — def can_undo(self)
- can_redo · method · L24-L25 — def can_redo(self)
- history · method · L28-L29 — def history(self)
- stage · method · L31-L36 — def stage(self, result, name, params)
- discard · method · L38-L39 — def discard(self)
- apply · method · L41-L49 — def apply(self)
- undo · method · L51-L54 — def undo(self)
- redo · method · L56-L59 — def redo(self)
- reset · method · L61-L64 — def reset(self)

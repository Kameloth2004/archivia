# src/archivia/gui_restoration_upscale.py

- _ExportWorker · class · L13-L26 — class _ExportWorker(QThread)
- __init__ · method · L17-L20 — def __init__(self, pixels, destination, source, format_, quality, parent)
- run · method · L22-L26 — def run(self)
- UpscaleDialog · class · L29-L122 — class UpscaleDialog(QDialog)
- __init__ · method · L30-L64 — def __init__(self, pixels, metadata, source, parent=None)
- _export · method · L66-L98 — def _export(self)
- _saved · method · L100-L102 — def _saved(self, path)
- _failed · method · L104-L105 — def _failed(self, error)
- _finished · method · L107-L111 — def _finished(self)
- reject · method · L113-L122 — def reject(self)

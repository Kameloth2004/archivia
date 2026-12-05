# src/archivia/restoration_ai_kandinsky_provider.py

- read_execution_report · function · L15-L36 — def read_execution_report(path, *, width, height, creativity, device, factor=1, overlap=25, tile_batch_size=1)
- read_runner_stages · function · L42-L58 — def read_runner_stages(path, seen, trace)
- stop_process · function · L61-L77 — def stop_process(process)
- KandinskyProvider · class · L80-L179 — class KandinskyProvider
- __init__ · method · L81-L93 — def __init__(self, preference, *, creativity=0, overlap=25, tile_batch_size=1, timeout=1800, trace=None)
- _mark · method · L95-L97 — def _mark(self, stage, **kwargs)
- check · method · L99-L108 — def check(self, model_dir)
- run · method · L110-L179 — def run(self, request, model_dir, cancel, progress)

"""Opt-in synchronous profiling, with exclusive and inclusive function costs."""
from __future__ import annotations

import cProfile
import pstats
import time
from pathlib import Path
from contextlib import contextmanager
import json


class PerformanceProfiler:
    """One instance per synchronous run; do not share across threads."""
    def __init__(self):
        self._stages = {}
        self._running = False

    @contextmanager
    def stage(self, name):
        start = time.perf_counter_ns()
        try:
            yield
        finally:
            row = self._stages.setdefault(name, {"calls": 0, "elapsed_ns": 0})
            row["calls"] += 1
            row["elapsed_ns"] += time.perf_counter_ns() - start

    def run(self, fn, *args, **kwargs):
        if self._running:
            raise RuntimeError("Profiler already running")
        self._running = True
        self._stages = {}
        profiler = cProfile.Profile()
        start = time.perf_counter_ns()
        try:
            result = profiler.runcall(fn, *args, **kwargs)
            elapsed = time.perf_counter_ns() - start
        finally:
            self._running = False
        stats = pstats.Stats(profiler)
        rows = []
        for (filename, line, function), (primitive, calls, own, cumulative, _) in stats.stats.items():
            # Avoid absolute local paths in exported reports; retain package
            # suffix where identifiable. Builtin descriptors remain unchanged.
            normalized = filename.replace("\\", "/")
            parts = normalized.split("/")
            if "archivia" in parts:
                normalized = "/".join(parts[parts.index("archivia"):])
            elif "numpy" in parts:
                normalized = "/".join(parts[parts.index("numpy"):])
            else:
                normalized = parts[-1]
            rows.append(dict(file=normalized, line=line, function=function,
                             primitive_calls=primitive, calls=calls,
                             own_seconds=own, cumulative_seconds=cumulative,
                             own_percent=100*own/stats.total_tt if stats.total_tt else 0.))
        rows.sort(key=lambda r: (-r["own_seconds"],r["file"],r["line"],r["function"]))
        return result, dict(schema_version=1, elapsed_ns=elapsed,
                            profiled_seconds=stats.total_tt,
                            total_calls=stats.total_calls,
                            stages=dict(self._stages), functions=rows)


def write_profile_json(path, report):
    """Explicit export only; never overwrite an existing file."""
    data = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
    with Path(path).open("x", encoding="utf-8") as f:
        f.write(data + "\n")

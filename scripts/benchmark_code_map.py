"""Compare a fixed full-file baseline against map-guided source excerpts.

Measures payload only, not end-to-end agent token usage or task success.
Run from a checkout containing the published map. No network or writes.
Optional: --tokens uses an already installed tiktoken o200k_base encoding.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MAP = ROOT / "docs/code-map"
CASES = (
    ("Harmonização", "restoration_ai_harmonize", "harmonize_local",
     "_refresh_harmony.operation"),
    ("Seleção por cor", "restoration_color_select", "select_color",
     "_edit_color_sample"),
    ("Composição LaMa", "restoration_ai_lama_masks", "compose_inpainting",
     "_compose_ai_preview"),
)


def git_show(commit, path):
    return subprocess.check_output(
        ["git", "show", f"{commit}:{path}"], cwd=ROOT).decode("utf-8")


def excerpt(source, span):
    first, last = (int(part.removeprefix("L")) for part in span.split("-"))
    lines = source.splitlines(keepends=True)
    if not 1 <= first <= last <= len(lines):
        raise ValueError("Intervalo inválido: " + span)
    return "".join(lines[first-1:last])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokens", action="store_true")
    args = parser.parse_args()
    encoder = None
    if args.tokens:
        import tiktoken
        encoder = tiktoken.get_encoding("o200k_base")
    commit_text = (MAP / "SOURCE_COMMIT.txt").read_text(encoding="utf-8")
    commit = commit_text.strip()
    if len(commit) != 40 or any(c not in "0123456789abcdef" for c in commit):
        raise ValueError("Commit de origem inválido")
    graph = json.loads((MAP / "wiring.json").read_text(encoding="utf-8"))
    nodes = {n["id"]: n for n in graph["nodes"]}
    gui = "src/archivia/gui_restoration.py"
    rows = []
    def measure(parts):
        return dict(bytes=sum(len(p.encode("utf-8")) for p in parts),
                    lines=sum(len(p.splitlines()) for p in parts),
                    tokens=sum(len(encoder.encode_ordinary(p)) for p in parts)
                    if encoder else None)
    for label, module, function, method in CASES:
        path = f"src/archivia/{module}.py"
        caller = gui + "#RestorationDialog." + method
        callee = path + "#" + function
        if not any(e["source"] == caller and e["target"] == callee
                   and e["relation"] == "calls" for e in graph["edges"]):
            raise ValueError("Relação não encontrada: " + label)
        # Refuse stale maps for the two measured source files.
        for file in (gui, path):
            if git_show(commit,file) != git_show("HEAD",file):
                raise ValueError("Mapa desatualizado: " + file)
        gui_text, motor = git_show(commit,gui), git_show(commit,path)
        dep = (MAP / "dependencies" / (path+".md")).read_text(encoding="utf-8")
        card = (MAP / "src/archivia" / (module+".md")).read_text(encoding="utf-8")
        baseline = measure([gui_text,motor])
        guided = measure([commit_text,dep,card,excerpt(gui_text,nodes[caller]["span"]),
                          excerpt(motor,nodes[callee]["span"])])
        row = dict(task=label,baseline=baseline,guided=guided,
                   byte_reduction_percent=round(100*(1-guided["bytes"]/baseline["bytes"]),2))
        if encoder:
            row["token_reduction_percent"]=round(100*(1-guided["tokens"]/baseline["tokens"]),2)
        rows.append(row)
    print(json.dumps(dict(source_commit=commit,
        scope="Known modules; full two files versus source commit, one index, one card and two exact spans. Graph used only by benchmark harness.",
        tokenizer="o200k_base" if encoder else None, cases=rows),
        ensure_ascii=True,indent=2))


if __name__ == "__main__":
    main()

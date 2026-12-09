"""Export a fresh local Trail-Code wiring map for remote repository readers.

Development-only tool. Requires Git, Python stdlib and Trail-Code on PATH.
Does not stage, commit or push anything.
"""
from __future__ import annotations

from collections import defaultdict
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "docs" / "code-map"
MARKER = ".archivia-code-map"
MARKER_CONTENT = "ArchivIA generated code map v1\n"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode("utf-8")


def ensure_clean():
    # Trail may add graft/ to .gitignore. Documentation exports are not inputs.
    status = git("status", "--porcelain=v1", "--untracked-files=all", "--",
                 ".", ":(exclude).gitignore", ":(exclude)docs/code-map",
                 ":(exclude)graft")
    # Trail 0.30.5 creates this search-only override alongside its cache.
    # Allow only the exact untracked generated file, not arbitrary changes
    # to an existing or customized .ignore.
    pending = status.splitlines()
    ignore = ROOT / ".ignore"
    if "?? .ignore" in pending and not ignore.is_symlink() and ignore.is_file():
        expected = [
            "# graft's cards are gitignored but should stay greppable: ripgrep reads",
            "# .ignore before .gitignore, so this re-admits the tree to search only.",
            "!graft/",
            "graft/.cache/",
            "graft/.graph/",
        ]
        if ignore.read_text(encoding="utf-8").splitlines() == expected:
            pending.remove("?? .ignore")
    if pending:
        raise ValueError("Existem alterações locais fora dos mapas: \n" + "\n".join(pending))


def source_path(value):
    if not isinstance(value, str) or "\\" in value or ":" in value:
        raise ValueError("Caminho inválido no grafo")
    path = PurePosixPath(value)
    if not value or path.is_absolute() or ".." in path.parts or path.as_posix() != value:
        raise ValueError("Caminho inválido no grafo: " + value)
    return path


def describe(node):
    return "{} [{}:{}]".format(node["id"], node["path"], node.get("span") or "?")


def write_export(graph, cache, target, tracked, commit, version):
    """Generate into an empty staging directory, with no Git side effects."""
    nodes, edges = graph["nodes"], graph["edges"]
    by_id = {}
    files = defaultdict(list)
    for node in nodes:
        path = source_path(node["path"]).as_posix()
        if path not in tracked:
            raise ValueError("Grafo inclui arquivo não rastreado: " + path)
        if node["id"] in by_id:
            raise ValueError("Identificador duplicado no grafo")
        by_id[node["id"]] = node
        files[path].append(node)

    incoming, outgoing = defaultdict(list), defaultdict(list)
    for edge in edges:
        source = by_id.get(edge["source"])
        dest = by_id.get(edge["target"])
        if source is not None:
            outgoing[source["path"]].append(edge)
        if dest is not None:
            incoming[dest["path"]].append(edge)

    def line(edge):
        def label(identifier):
            node = by_id.get(identifier)
            return describe(node) if node is not None else identifier + " [referência não resolvida]"
        return "- {} --{} ({})--> {}".format(
            label(edge["source"]), edge["relation"],
            edge.get("confidence", "?"), label(edge["target"]))

    def put(path, content):
        file = target / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(content, encoding="utf-8", newline="\n")

    index = ["# Mapa estrutural do ArchivIA", "",
             "Gerado por Trail-Code " + version + ".",
             "Commit analisado: " + commit + ".", "",
             "Consulte primeiro o índice de dependências do módulo relevante.",
             "O grafo é uma extração estática: confirme as relações no código.",
             "Referências não resolvidas não são prova de dependência externa.",
             "O commit do mapa pode ser posterior ao commit analisado.",
             "Compare os arquivos de código com o commit analisado antes de editar.",
             "", "## Índices por arquivo", ""]
    for path, members in sorted(files.items()):
        relative = PurePosixPath("dependencies") / (path + ".md")
        index.append("- [" + path + "](" + relative.as_posix() + ")")
        body = ["# " + path, "", "## Símbolos", ""]
        for node in sorted(members, key=lambda n: n["id"]):
            body.append("- " + describe(node))
        body += ["", "## Relações de saída", ""]
        body += sorted(line(e) for e in outgoing[path])
        body += ["", "## Relações de entrada", ""]
        body += sorted(line(e) for e in incoming[path])
        put(relative, "\n".join(body) + "\n")

    # Preserve native cards, but never copy cache or arbitrary files.
    native_index = cache / "INDEX.md"
    if not native_index.is_file():
        raise ValueError("INDEX.md nativo não encontrado")
    shutil.copyfile(native_index, target / "GRAFT_INDEX.md")
    cards = 0
    for folder in ("src", "tests", "scripts"):
        source = cache / folder
        if not source.is_dir():
            continue
        for file in sorted(source.rglob("*.md")):
            if file.is_symlink():
                raise ValueError("Card simbólico não permitido")
            relative = file.relative_to(cache)
            dest = target / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, dest)
            cards += 1

    index += ["", "## Arquivos adicionais", "",
              "- GRAFT_INDEX.md: índice nativo.",
              "- src/, tests/, scripts/: cards nativos, quando presentes.",
              "- wiring.json: grafo integral (arquivo de referência; não ler por padrão).",
              "- SOURCE_COMMIT.txt: commit de origem.", "",
              "Nós: {} | Relações: {} | Cards copiados: {}".format(
                  len(nodes), len(edges), cards)]
    put("INDEX.md", "\n".join(index) + "\n")
    put("SOURCE_COMMIT.txt", commit + "\n")
    put("wiring.json", json.dumps(graph, ensure_ascii=False, separators=(",", ":")) + "\n")
    put(MARKER, MARKER_CONTENT)
    return len(nodes), len(edges), cards


def main():
    ensure_clean()
    if DEST.exists() and (
            DEST.is_symlink() or not (DEST / MARKER).is_file()
            or (DEST / MARKER).read_text(encoding="utf-8") != MARKER_CONTENT):
        raise ValueError("Destino existente não pertence ao exportador: " + str(DEST))
    trail = shutil.which("trail.cmd" if os.name == "nt" else "trail")
    if not trail:
        raise ValueError("Trail-Code não encontrado no PATH")
    env = dict(os.environ, DO_NOT_TRACK="1")
    commit = git("rev-parse", "HEAD").strip()
    version = subprocess.check_output([trail, "--version"], cwd=ROOT, env=env).decode().strip()
    subprocess.run([trail, "build"], cwd=ROOT, env=env, check=True)
    ensure_clean()
    if git("rev-parse", "HEAD").strip() != commit:
        raise ValueError("HEAD alterado durante a geração")
    tracked = set(git("ls-files", "-z").split("\0"))
    cache = ROOT / "graft"
    graph = json.loads((cache / ".graph" / "wiring.json").read_text(encoding="utf-8"))
    DEST.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".code-map-", dir=DEST.parent) as tmp:
        staging = Path(tmp) / "new"
        staging.mkdir()
        stats = write_export(graph, cache, staging, tracked, commit, version)
        backup = Path(tmp) / "previous"
        if DEST.exists():
            DEST.rename(backup)
        try:
            staging.rename(DEST)
        except OSError:
            if backup.exists():
                backup.rename(DEST)
            raise
    print("Exportados: {} nós, {} relações, {} cards.".format(*stats))
    print("Origem:", commit)
    print("Destino:", DEST)
    print("Revise os arquivos antes de adicionar ao Git.")


if __name__ == "__main__":
    # Git Bash on Windows commonly exposes redirected UTF-8 streams rather
    # than a native console; avoid legacy code-page output in that case.
    if os.name == "nt":
        for stream in (sys.stdout, sys.stderr):
            if not stream.isatty() and hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        raise SystemExit("Falha na exportação: " + str(exc))

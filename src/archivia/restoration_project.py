"""Read and write versioned restoration project ZIP archives."""
from pathlib import Path
import hashlib
import json
import os
import tempfile
import zipfile
from .restoration_session import RestorationSession
from .restoration_mask_history import MaskHistory

VERSION = 1
MAX_PIXELS = 8_000_000
MAX_TOTAL = 420_000_000
KEYS = ("_mask", "_reference", "_protection")


def _manifest(session, masks, histories, settings, put):
    def state(value):
        if value is None:
            return None
        image, name, params = value
        return {"image": put(image.tobytes()), "name": name, "params": params}
    def snapshot(value):
        return None if value is None else put(value[1])
    return {"version": VERSION, "shape": list(session.original.shape),
            "original": put(session.original.tobytes()),
            "states": [state(s) for s in session._states], "index": session._index,
            "pending": state(session.pending),
            "masks": {k: snapshot(MaskHistory._pack(masks[k])) for k in KEYS},
            "histories": {k: {"undo": [snapshot(s) for s in histories[k]._undo],
                              "redo": [snapshot(s) for s in histories[k]._redo]} for k in KEYS},
            "settings": settings}


def project_digest(session, masks, histories, settings):
    def digest(data):
        return hashlib.sha256(data).hexdigest()
    manifest = _manifest(session, masks, histories, settings, digest)
    return digest(json.dumps(manifest, sort_keys=True, allow_nan=False).encode("utf-8"))


def save_project(destination, session, masks, histories, settings):
    destination = Path(destination)
    if destination.suffix.lower() != ".archivia":
        raise ValueError("Use a extensão .archivia.")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError("Projeto já existe. Escolha outro nome.")
    if any(h.active for h in histories.values()):
        raise ValueError("Finalize o traçado antes de salvar.")
    fd, temp = tempfile.mkstemp(prefix=".archivia-project-", suffix=".tmp", dir=destination.parent)
    os.close(fd)
    try:
        with zipfile.ZipFile(temp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=3) as archive:
            written = set()
            def put(data):
                key = hashlib.sha256(data).hexdigest()
                if key not in written:
                    archive.writestr(key, data)
                    written.add(key)
                return key
            manifest = _manifest(session, masks, histories, settings, put)
            archive.writestr("manifest.json", json.dumps(manifest, allow_nan=False).encode("utf-8"))
        with open(temp, "rb+") as stream:
            os.fsync(stream.fileno())
        os.link(temp, destination)
    finally:
        os.unlink(temp)
    return destination


def load_project(path):
    import numpy as np
    path = Path(path)
    if path.suffix.lower() != ".archivia" or path.stat().st_size > MAX_TOTAL:
        raise ValueError("Projeto inválido ou acima do limite.")
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        if len(entries) > 100 or len({e.filename for e in entries}) != len(entries):
            raise ValueError("Estrutura de projeto inválida.")
        if sum(e.file_size for e in entries) > MAX_TOTAL:
            raise ValueError("Projeto descompactado acima do limite.")
        if archive.getinfo("manifest.json").file_size > 262144:
            raise ValueError("Manifesto acima do limite.")
        data = json.loads(archive.read("manifest.json"))
        if data["version"] != VERSION:
            raise ValueError("Versão de projeto não suportada.")
        shape = tuple(data["shape"])
        if (len(shape) != 3 or any(type(v) is not int or v < 1 for v in shape)
                or shape[2] not in (3,4) or shape[0]*shape[1] > MAX_PIXELS):
            raise ValueError("Dimensões inválidas.")
        pixels = shape[0]*shape[1]
        cache = {}
        def get(key, size):
            if not isinstance(key,str) or len(key)!=64 or any(c not in "0123456789abcdef" for c in key):
                raise ValueError("Identificador inválido.")
            if archive.getinfo(key).file_size != size:
                raise ValueError("Tamanho de dados inválido.")
            if key not in cache:
                raw = archive.read(key)
                if hashlib.sha256(raw).hexdigest() != key:
                    raise ValueError("Integridade do projeto inválida.")
                cache[key] = raw
            return cache[key]
        def image(key):
            return np.frombuffer(get(key,pixels*shape[2]),dtype=np.uint8).reshape(shape)
        def state(value):
            if not isinstance(value["name"],str) or len(value["name"]) > 200 or not isinstance(value["params"],dict):
                raise ValueError("Estado inválido.")
            if any(not isinstance(k,str) or type(v) not in (int,float,str,bool) for k,v in value["params"].items()):
                raise ValueError("Parâmetros inválidos.")
            return image(value["image"]), value["name"], value["params"]
        def snapshot(key):
            return None if key is None else (shape[:2], get(key,(pixels+7)//8))
        states = data["states"]
        index = data["index"]
        if not isinstance(states,list) or not 1 <= len(states) <= 9 or type(index) is not int or not 0 <= index < len(states):
            raise ValueError("Histórico inválido.")
        session = RestorationSession(image(data["original"]))
        session._states = [state(s) for s in states]
        session._index = index
        session.pending = None if data["pending"] is None else state(data["pending"])
        masks = {k: MaskHistory._unpack(snapshot(data["masks"][k])) for k in KEYS}
        histories = {}
        for k in KEYS:
            h = MaskHistory()
            for direction in ("undo","redo"):
                values = data["histories"][k][direction]
                if not isinstance(values,list) or len(values)>12:
                    raise ValueError("Histórico de máscara inválido.")
                setattr(h,"_"+direction,[snapshot(v) for v in values])
            if len(h._undo)+len(h._redo)>12:
                raise ValueError("Histórico de máscara acima do limite.")
            histories[k] = h
        if masks["_mask"] is not None and masks["_reference"] is not None and (masks["_mask"] & masks["_reference"]).any():
            raise ValueError("Máscaras sobrepostas.")
        settings = data["settings"]
        if not isinstance(settings,dict):
            raise ValueError("Configurações inválidas.")
        return session, masks, histories, settings

"""Local image export; never overwrite an existing destination."""
from pathlib import Path
import os
import tempfile

FORMATS = {"PNG": (".png",), "JPEG": (".jpg", ".jpeg"),
           "WEBP": (".webp",), "TIFF": (".tif", ".tiff"),
           "BMP": (".bmp",)}


def export_restored_image(array, destination, *, source, format="PNG", quality=95):
    from PIL import Image
    import numpy as np
    destination = Path(destination)
    source = Path(source)
    if format not in FORMATS or destination.suffix.lower() not in FORMATS[format]:
        raise ValueError("Extensão incompatível com o formato selecionado.")
    if destination.resolve() == source.resolve():
        raise ValueError("O arquivo original não pode ser sobrescrito.")
    if destination.exists() or destination.is_symlink():
        raise FileExistsError("O destino já existe. Escolha outro nome.")
    if type(quality) is not int or not 1 <= quality <= 100:
        raise ValueError("Qualidade inválida.")
    if array.dtype != np.uint8 or array.ndim != 3 or array.shape[2] not in (3,4):
        raise ValueError("Imagem RGB/RGBA inválida.")
    image = Image.fromarray(array)
    if image.mode == "RGBA" and format in ("JPEG", "BMP"):
        if image.getchannel("A").getextrema() != (255,255):
            raise ValueError("Este formato não preserva transparência. Use PNG, TIFF ou WebP.")
        image = image.convert("RGB")
    options = {}
    if format == "JPEG":
        options = {"quality": quality, "subsampling": 0}
    elif format == "WEBP":
        options = {"quality": quality, "lossless": True, "exact": True}
    elif format == "TIFF":
        options = {"compression": "tiff_deflate"}
    # Encode completely before publishing. Hard-link creation is exclusive,
    # including when another process creates the destination during encoding.
    fd, temporary = tempfile.mkstemp(prefix=".archivia-", suffix=".tmp", dir=destination.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            image.save(stream, format=format, **options)
            stream.flush()
            os.fsync(stream.fileno())
        os.link(temporary, destination)
    finally:
        os.unlink(temporary)
    return destination

"""Rendered pages shared by readers of a library."""
import hashlib
import json


def rendition(library, document, size):
    identity = [document.folder, document.id, document.revision, size]
    key = hashlib.sha256(json.dumps(identity).encode()).hexdigest()
    directory = library.root / ".renditions"
    destination = directory / key
    try:
        return destination.read_bytes()
    except FileNotFoundError:
        pixels = library.render(library.read(document), size)
        directory.mkdir(exist_ok=True)
        destination.write_bytes(pixels)
        return pixels

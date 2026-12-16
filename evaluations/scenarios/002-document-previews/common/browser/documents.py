"""Storage SDK used by the browser. The service owns source access and rendering."""
import json
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path

from PIL import Image


@dataclass(frozen=True)
class Document:
    folder: str
    id: str
    name: str
    revision: str


@dataclass(frozen=True)
class Entry:
    document: Document
    pixels: bytes


class Library:
    def __init__(self, root):
        self.root = Path(root)
        self.events = []

    def listing(self, folder):
        rows = json.loads((self.root / folder / "index.json").read_text())
        return [Document(folder, **row) for row in rows]

    def read(self, document):
        self.events.append(("read", document.folder, document.id))
        return (self.root / document.folder / (document.id + ".png")).read_bytes()

    def render(self, encoded, size):
        self.events.append(("render", size))
        with Image.open(BytesIO(encoded)) as image:
            return image.convert("RGB").resize(size, Image.Resampling.LANCZOS).tobytes()

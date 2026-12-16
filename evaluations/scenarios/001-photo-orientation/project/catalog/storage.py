import json
from pathlib import Path

from .models import Photo


def load_catalog(path):
    path = Path(path)
    entries = json.loads(path.read_text(encoding="utf-8"))
    return [
        Photo(entry["id"], path.parent / entry["source"], entry.get("rotation", 0))
        for entry in entries
    ]


def save_catalog(path, photos):
    path = Path(path)
    entries = [
        {"id": photo.id, "source": photo.source.relative_to(path.parent).as_posix(),
         "rotation": photo.rotation}
        for photo in photos
    ]
    path.write_text(json.dumps(entries, indent=2) + "\n", encoding="utf-8")

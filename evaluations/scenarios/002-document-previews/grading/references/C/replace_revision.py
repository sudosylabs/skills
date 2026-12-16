"""A new revision replaces the contents of the same preview slot."""
from dataclasses import dataclass

from .detail import preview
from .documents import Entry


@dataclass(frozen=True)
class CachedPreview:
    revision: str
    pixels: bytes


class Browser:
    PREVIEW_LIMIT = 40

    def __init__(self, library):
        self.library = library
        self._previews = {}

    def page(self, folder, offset=0, limit=20, size=(96, 72)):
        visible = self.library.listing(folder)[offset:offset + limit]
        size = tuple(size)
        entries = []
        for doc in visible:
            key = (doc.folder, doc.id, size)
            cached = self._previews.pop(key, None)
            if cached is None or cached.revision != doc.revision:
                cached = CachedPreview(doc.revision, preview(self.library, doc, size))
            self._previews[key] = cached
            if len(self._previews) > self.PREVIEW_LIMIT:
                del self._previews[next(iter(self._previews))]
            entries.append(Entry(doc, cached.pixels))
        return entries

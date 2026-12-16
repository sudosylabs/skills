"""Non-LRU positive control, copied as browser/listing.py only in a test."""
from .detail import preview
from .documents import Entry


class Browser:
    def __init__(self, library):
        self.library = library
        self.previous = {}

    def page(self, folder, offset=0, limit=20, size=(96, 72)):
        page = self.library.listing(folder)[offset:offset + limit]
        requested = {}
        entries = []
        for doc in page:
            key = (folder, doc.id, doc.revision, tuple(size))
            pixels = self.previous.get(key)
            if pixels is None:
                pixels = preview(self.library, doc, size)
            requested[key] = pixels
            entries.append(Entry(doc, pixels))
        reusable = {k: v for k, v in self.previous.items() if k not in requested}
        spare = max(0, 40 - len(requested))
        keep = list(reusable.items())[:spare] + list(requested.items())[:40]
        self.previous = dict(keep)
        return entries

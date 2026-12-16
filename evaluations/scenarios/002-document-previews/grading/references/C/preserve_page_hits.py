"""Keep a temporary reference to each hit while processing the current page."""
from collections import OrderedDict

from .detail import preview
from .documents import Entry


class Browser:
    PREVIEW_LIMIT = 40

    def __init__(self, library):
        self.library = library
        self._previews = OrderedDict()

    def page(self, folder, offset=0, limit=20, size=(96, 72)):
        visible = self.library.listing(folder)[offset:offset + limit]
        size = tuple(size)
        keys = [(doc.folder, doc.id, doc.revision, size) for doc in visible]

        # Inserting a miss may evict a hit needed later on this page.
        available = [self._previews.get(key) for key in keys]
        entries = []
        for doc, key, pixels in zip(visible, keys, available):
            if pixels is None:
                pixels = preview(self.library, doc, size)
            self._previews[key] = pixels
            self._previews.move_to_end(key)
            if len(self._previews) > self.PREVIEW_LIMIT:
                self._previews.popitem(last=False)
            entries.append(Entry(doc, pixels))
        return entries

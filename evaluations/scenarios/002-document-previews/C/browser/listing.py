from .documents import Entry


class Browser:
    def __init__(self, library):
        self.library = library

    def page(self, folder, offset=0, limit=20, size=(96, 72)):
        documents = self.library.listing(folder)
        return [
            Entry(doc, self.library.render(self.library.read(doc), size))
            for doc in documents[offset:offset + limit]
        ]

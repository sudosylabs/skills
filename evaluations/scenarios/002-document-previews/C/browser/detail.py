def preview(library, document, size):
    return library.render(library.read(document), size)

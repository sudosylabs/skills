from .renditions import rendition


def preview(library, document, size):
    return rendition(library, document, size)

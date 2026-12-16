from .images import render_photo


def create_preview(photo):
    image = render_photo(photo)
    image.thumbnail((96, 96))
    return image

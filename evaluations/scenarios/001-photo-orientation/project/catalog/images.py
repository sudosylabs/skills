from PIL import Image


def load_original(path):
    with Image.open(path) as source:
        return source.convert("RGB")


def apply_rotation(image, degrees):
    return image.rotate(-degrees, expand=True)


def render_photo(photo):
    return apply_rotation(load_original(photo.source), photo.rotation)

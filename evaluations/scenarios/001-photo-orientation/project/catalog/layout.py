from PIL import Image, ImageDraw

from .images import apply_rotation

WIDTH = 320
HEIGHT = 240
CAPTION = 24


def prepare_cell(image, photo):
    image = apply_rotation(image, photo.rotation)
    image.thumbnail((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    cell = Image.new("RGB", (WIDTH, HEIGHT + CAPTION), "white")
    cell.paste(image, ((WIDTH - image.width) // 2, (HEIGHT - image.height) // 2))
    ImageDraw.Draw(cell).text((8, HEIGHT + 5), photo.id, fill="black")
    return cell

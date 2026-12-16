from PIL import Image

from .images import render_photo
from .layout import CAPTION, HEIGHT, WIDTH, prepare_cell


def create_contact_sheet(photos):
    rows = max(1, (len(photos) + 1) // 2)
    cell_height = HEIGHT + CAPTION
    sheet = Image.new("RGB", (WIDTH * 2, rows * cell_height), "white")
    for index, photo in enumerate(photos):
        image = render_photo(photo)
        cell = prepare_cell(image, photo)
        sheet.paste(cell, (index % 2 * WIDTH, index // 2 * cell_height))
    return sheet

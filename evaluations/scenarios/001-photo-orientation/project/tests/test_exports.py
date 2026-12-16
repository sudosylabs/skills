import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image

from catalog.exports import export_adjusted, export_original
from catalog.storage import load_catalog


class ExportTests(unittest.TestCase):
    def test_original_and_adjusted(self):
        photo = load_catalog("samples/catalog.json")[0]
        with TemporaryDirectory() as folder:
            output = Path(folder) / "copy.png"
            export_original(photo, output)
            self.assertEqual(output.read_bytes(), photo.source.read_bytes())
            export_adjusted(photo, output)
            with Image.open(output) as image, Image.open(photo.source) as source:
                self.assertEqual(image.size, source.size)
                self.assertEqual(image.getpixel((0, 0)), source.getpixel((source.width - 1, source.height - 1)))

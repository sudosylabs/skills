import unittest
from dataclasses import replace

from catalog.library import create_preview
from catalog.storage import load_catalog


class LibraryTests(unittest.TestCase):
    def test_preview_dimensions(self):
        photo = load_catalog("samples/catalog.json")[0]
        for degrees, size in [(0, (96, 64)), (90, (64, 96)), (180, (96, 64)), (270, (64, 96))]:
            with self.subTest(rotation=degrees):
                self.assertEqual(create_preview(replace(photo, rotation=degrees)).size, size)

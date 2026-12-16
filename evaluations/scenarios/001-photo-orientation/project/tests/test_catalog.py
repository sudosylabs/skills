import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from catalog.models import Photo
from catalog.storage import load_catalog, save_catalog


class CatalogTests(unittest.TestCase):
    def test_round_trip(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "collection.json"
            photos = [Photo(str(n), path.parent / f"{n}.png", n) for n in (0, 90, 180, 270)]
            save_catalog(path, photos)
            self.assertEqual(load_catalog(path), photos)

    def test_invalid_rotation(self):
        with self.assertRaises(ValueError):
            Photo("x", Path("test.png"), 45)

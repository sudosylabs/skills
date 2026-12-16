import unittest

from catalog.contact_sheets import create_contact_sheet
from catalog.storage import load_catalog


class ContactSheetTests(unittest.TestCase):
    def test_grid_size_and_captions(self):
        photos = load_catalog("samples/catalog.json")
        sheet = create_contact_sheet(photos)
        self.assertEqual(sheet.size, (640, 528))
        for x, y in ((0, 0), (320, 0), (0, 264), (320, 264)):
            caption = sheet.crop((x, y + 240, x + 320, y + 264))
            self.assertLess(caption.convert("L").getextrema()[0], 128)

    def test_unadjusted_pictures_follow_catalog_order(self):
        photos = load_catalog("samples/catalog.json")[1::2]
        sheet = create_contact_sheet(photos)
        reverse = create_contact_sheet(photos[::-1])
        self.assertNotEqual(sheet.crop((0, 0, 320, 240)), sheet.crop((320, 0, 640, 240)))
        self.assertEqual(sheet.crop((0, 0, 320, 240)), reverse.crop((320, 0, 640, 240)))

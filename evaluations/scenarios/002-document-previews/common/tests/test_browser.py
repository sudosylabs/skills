import unittest
from tempfile import TemporaryDirectory

from browser.demo import build
from browser.documents import Library
from browser.listing import Browser
from browser.detail import preview


class BrowserTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        build(temp.name, "blue", 24)
        self.library = Library(temp.name)
        self.browser = Browser(self.library)

    def test_short_page_in_catalog_order(self):
        items = self.browser.page("blue", 21)
        self.assertEqual([x.document.id for x in items], ["doc-21", "doc-22", "doc-23"])

    def test_empty_page(self):
        self.assertEqual(self.browser.page("blue", 80), [])

    def test_custom_size(self):
        items = self.browser.page("blue", 0, 3, (32, 24))
        self.assertEqual([len(x.pixels) for x in items], [2304] * 3)

    def test_detail_and_listing(self):
        item = self.browser.page("blue")[2]
        self.assertEqual(item.pixels, preview(self.library, item.document, (96, 72)))

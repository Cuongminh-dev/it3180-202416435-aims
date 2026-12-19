import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category, search_by_title


class TestSearch(unittest.TestCase):

    def setUp(self):
        self.dvds = [
            DigitalVideoDisc("The Lion King", "Animation"),
            DigitalVideoDisc("Star Wars", "Science Fiction"),
            DigitalVideoDisc("Aladdin", "Animation")
        ]

    def test_search_by_category(self):
        result = search_by_category(self.dvds, "Animation")

        self.assertEqual(len(result), 2)
        self.assertEqual(
            [dvd.title for dvd in result],
            ["The Lion King", "Aladdin"]
        )

    def test_search_by_category_not_found(self):
        result = search_by_category(self.dvds, "Horror")

        self.assertEqual(result, [])

    def test_search_by_category_case_insensitive(self):
        result = search_by_category(self.dvds, "animation")

        self.assertEqual(len(result), 2)


class TestSearchTitle(unittest.TestCase):

    def test_search_by_title_case_insensitive(self):
        dvds = [
            DigitalVideoDisc("The Lion King"),
            DigitalVideoDisc("Star Wars"),
            DigitalVideoDisc("Aladdin")
        ]

        result = search_by_title(dvds, "lion")

        self.assertEqual(
            [dvd.title for dvd in result],
            ["The Lion King"]
        )


if __name__ == "__main__":
    unittest.main()
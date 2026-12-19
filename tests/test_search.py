import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_title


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
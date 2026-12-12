import unittest

from comic_catalogue.application.list_genres import ListGenres


class TestListGenres(unittest.TestCase):

    def test_returns_all_genres(self):
        use_case = ListGenres()

        result = use_case.execute()

        expected_genres = [
            "Action",
            "Adventure",
            "Comedy",
            "Drama",
            "Fantasy",
            "Horror",
            "Science Fiction",
            "Superhero",
        ]

        self.assertEqual(result, expected_genres)


if __name__ == "__main__":
    unittest.main()
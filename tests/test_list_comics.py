
import unittest
from unittest.mock import Mock

from comic_catalogue.application.list_comics import ListComics
from comic_catalogue.domain.repositories.comic_repository import ComicRepository
from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre


class TestListComics(unittest.TestCase):

    def setUp(self):
        self.repository = Mock(spec=ComicRepository)
        self.use_case = ListComics(self.repository)

    def test_returns_comics_from_repository(self):
        expected_comics = []
        self.repository.list.return_value = expected_comics

        result = self.use_case.execute()

        self.assertEqual(result, expected_comics)
        self.repository.list.assert_called_once_with(
            genre=None,
            condition=None,
            is_available=None,
            title_query=None,
        )

    def test_passes_filters_to_repository(self):
        self.repository.list.return_value = []

        self.use_case.execute(
            genre=Genre.SUPERHERO,
            condition=Condition.MINT,
            is_available=True,
            title_query="Batman",
        )

        self.repository.list.assert_called_once_with(
            genre=Genre.SUPERHERO,
            condition=Condition.MINT,
            is_available=True,
            title_query="Batman",
        )


if __name__ == "__main__":
    unittest.main()



from decimal import Decimal
import unittest
from unittest.mock import Mock

from comic_catalogue.application.get_comic import GetComic
from comic_catalogue.domain.entities.comic import Comic
from comic_catalogue.domain.errors import ComicNotFoundError
from comic_catalogue.domain.repositories.comic_repository import ComicRepository
from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre


class TestGetComic(unittest.TestCase):

    def setUp(self):
        self.repository = Mock(spec=ComicRepository)
        self.use_case = GetComic(self.repository)

    def test_returns_comic_when_found(self):
        comic = Comic(
            id=1,
            title="Batman",
            genre=Genre.SUPERHERO,
            condition=Condition.MINT,
            description="A secondhand Batman comic",
            price=Decimal("10.00"),
        )

        self.repository.get_by_id.return_value = comic

        result = self.use_case.execute(1)

        self.assertEqual(result, comic)
        self.repository.get_by_id.assert_called_once_with(1)

    def test_raises_error_when_comic_not_found(self):
        self.repository.get_by_id.return_value = None

        with self.assertRaises(ComicNotFoundError):
            self.use_case.execute(999)

        self.repository.get_by_id.assert_called_once_with(999)


if __name__ == "__main__":
    unittest.main()

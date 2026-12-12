
import unittest
from unittest.mock import MagicMock

from ordering.application.ports.comic_availability import ComicForOrder
from ordering.application.place_order import PlaceOrder
from ordering.domain.errors import EmptyOrderError, DuplicateComicIdError


class TestPlaceOrder(unittest.TestCase):

    def setUp(self):
        self.unit_of_work_factory = MagicMock()
        self.use_case = PlaceOrder(self.unit_of_work_factory)

    def test_empty_comic_list_raises_error(self):
        with self.assertRaises(EmptyOrderError):
            self.use_case.execute([])

        self.unit_of_work_factory.assert_not_called()

    def test_duplicate_comic_ids_raise_error(self):
        with self.assertRaises(DuplicateComicIdError):
            self.use_case.execute([1, 2, 1])

        self.unit_of_work_factory.assert_not_called()

    def test_successfully_places_order(self):
        unit_of_work = MagicMock()
        self.unit_of_work_factory.return_value.__enter__.return_value = unit_of_work

        unit_of_work.comic_availability.reserve_available.return_value = [
            ComicForOrder(comic_id=1, title="Batman"),
            ComicForOrder(comic_id=2, title="Superman"),
        ]

        result = self.use_case.execute([1, 2])

        unit_of_work.comic_availability.reserve_available.assert_called_once_with([1, 2])
        unit_of_work.orders.add.assert_called_once_with(result)
        unit_of_work.commit.assert_called_once()

        self.assertEqual(len(result.items), 2)
        self.assertEqual(result.items[0].title, "Batman")
        self.assertEqual(result.items[1].title, "Superman")


if __name__ == "__main__":
    unittest.main()


import unittest
from unittest.mock import MagicMock
from uuid import uuid4

from ordering.application.cancel_order import CancelOrder
from ordering.domain.entities.order import Order, OrderItem
from ordering.domain.errors import OrderNotFoundError


class TestCancelOrder(unittest.TestCase):

    def setUp(self):
        self.unit_of_work_factory = MagicMock()
        self.unit_of_work = MagicMock()

        self.unit_of_work_factory.return_value.__enter__.return_value = (
            self.unit_of_work
        )

        self.use_case = CancelOrder(self.unit_of_work_factory)

    def test_successfully_cancels_order(self):
        order_id = uuid4()

        order = Order(
            id=order_id,
            items=[
                OrderItem(comic_id=1, title="Batman"),
                OrderItem(comic_id=2, title="Superman"),
            ],
        )

        self.unit_of_work.orders.get_by_id.return_value = order

        self.use_case.execute(order_id)

        self.unit_of_work.orders.get_by_id.assert_called_once_with(order_id)
        self.unit_of_work.comic_availability.release.assert_called_once_with(
            [1, 2]
        )
        self.unit_of_work.orders.delete.assert_called_once_with(order_id)
        self.unit_of_work.commit.assert_called_once()

    def test_order_not_found_raises_error(self):
        order_id = uuid4()
        self.unit_of_work.orders.get_by_id.return_value = None

        with self.assertRaises(OrderNotFoundError):
            self.use_case.execute(order_id)

        self.unit_of_work.comic_availability.release.assert_not_called()
        self.unit_of_work.orders.delete.assert_not_called()
        self.unit_of_work.commit.assert_not_called()


if __name__ == "__main__":
    unittest.main()

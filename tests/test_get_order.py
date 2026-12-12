
import unittest
from unittest.mock import MagicMock
from uuid import uuid4

from ordering.application.get_order import GetOrder
from ordering.domain.errors import OrderNotFoundError


class TestGetOrder(unittest.TestCase):

    def setUp(self):
        self.unit_of_work_factory = MagicMock()
        self.unit_of_work = MagicMock()

        self.unit_of_work_factory.return_value.__enter__.return_value = (
            self.unit_of_work
        )

        self.use_case = GetOrder(self.unit_of_work_factory)

    def test_returns_order_when_found(self):
        order_id = uuid4()
        expected_order = MagicMock()

        self.unit_of_work.orders.get_by_id.return_value = expected_order

        result = self.use_case.execute(order_id)

        self.unit_of_work.orders.get_by_id.assert_called_once_with(order_id)
        self.assertIs(result, expected_order)

    def test_order_not_found_raises_error(self):
        order_id = uuid4()
        self.unit_of_work.orders.get_by_id.return_value = None

        with self.assertRaises(OrderNotFoundError):
            self.use_case.execute(order_id)

        self.unit_of_work.orders.get_by_id.assert_called_once_with(order_id)


if __name__ == "__main__":
    unittest.main()

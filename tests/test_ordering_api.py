
import unittest
from types import SimpleNamespace
from unittest.mock import Mock
from uuid import uuid4

from fastapi.testclient import TestClient

from main import app
from ordering.api.dependencies import (
    get_cancel_order,
    get_get_order,
    get_place_order,
)
from ordering.domain.errors import (
    OrderNotFoundError,
    EmptyOrderError,
    DuplicateComicIdError,
    ComicUnavailableError,
    ComicNotFoundError,
)


class TestOrderingAPI(unittest.TestCase):

    def setUp(self):
        self.place_order = Mock()
        self.get_order = Mock()
        self.cancel_order = Mock()

        self.original_overrides = app.dependency_overrides.copy()

        app.dependency_overrides[get_place_order] = (
            lambda: self.place_order
        )
        app.dependency_overrides[get_get_order] = (
            lambda: self.get_order
        )
        app.dependency_overrides[get_cancel_order] = (
            lambda: self.cancel_order
        )

        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()
        app.dependency_overrides.update(self.original_overrides)

    def test_place_order(self):
        order_id = uuid4()

        order = SimpleNamespace(
            id=order_id,
            items=[
                SimpleNamespace(comic_id=1, title="Batman")
            ],
        )

        self.place_order.execute.return_value = order

        response = self.client.post(
            "/api/v1/orders",
            json={"comic_ids": [1]},
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["id"], str(order_id))
        self.assertEqual(response.json()["items"][0]["title"], "Batman")
        self.assertEqual(
            response.headers["location"],
            f"/api/v1/orders/{order_id}",
        )

        self.place_order.execute.assert_called_once_with([1])

    def test_get_order(self):
        order_id = uuid4()

        order = SimpleNamespace(
            id=order_id,
            items=[
                SimpleNamespace(comic_id=1, title="Batman")
            ],
        )

        self.get_order.execute.return_value = order

        response = self.client.get(
            f"/api/v1/orders/{order_id}"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["id"], str(order_id))
        self.assertEqual(response.json()["items"][0]["title"], "Batman")

        self.get_order.execute.assert_called_once_with(order_id)

    def test_cancel_order(self):
        order_id = uuid4()

        response = self.client.delete(
            f"/api/v1/orders/{order_id}"
        )

        self.assertEqual(response.status_code, 204)
        self.assertEqual(response.content, b"")

        self.cancel_order.execute.assert_called_once_with(order_id)

    def test_get_unknown_order_returns_404(self):
        order_id = uuid4()

        self.get_order.execute.side_effect = OrderNotFoundError(
            "Order not found"
        )

        response = self.client.get(
            f"/api/v1/orders/{order_id}"
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(
            response.json(),
            {"detail": "Order not found"},
        )

    def test_empty_comic_list_returns_422(self):
        response = self.client.post(
            "/api/v1/orders",
            json={"comic_ids": []},
        )

        self.assertEqual(response.status_code, 422)
        self.place_order.execute.assert_not_called()

    def test_duplicate_comic_ids_return_422(self):
        self.place_order.execute.side_effect = DuplicateComicIdError(
            "Duplicate comic IDs"
        )

        response = self.client.post(
            "/api/v1/orders",
            json={"comic_ids": [1, 1]},
        )

        self.assertEqual(response.status_code, 422)
        self.assertEqual(
            response.json(),
            {"detail": "A comic ID may only appear once in an order"},
        )

    def test_unavailable_comic_returns_409(self):
        self.place_order.execute.side_effect = ComicUnavailableError(
            "Comic unavailable"
        )

        response = self.client.post(
            "/api/v1/orders",
            json={"comic_ids": [1]},
        )

        self.assertEqual(response.status_code, 409)

    def test_missing_comic_returns_404(self):
        self.place_order.execute.side_effect = ComicNotFoundError(
            "Comic not found"
        )

        response = self.client.post(
            "/api/v1/orders",
            json={"comic_ids": [999]},
        )

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()


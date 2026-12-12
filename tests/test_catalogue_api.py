
import unittest

from fastapi.testclient import TestClient
from main import app


class TestCatalogueAPI(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_get_genres(self):
        response = self.client.get("/api/v1/genres")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            [
                "Action",
                "Adventure",
                "Comedy",
                "Drama",
                "Fantasy",
                "Horror",
                "Science Fiction",
                "Superhero",
            ],
        )

    def test_get_conditions(self):
        response = self.client.get("/api/v1/conditions")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            [
                "Mint",
                "Near Mint",
                "Very Fine",
                "Fine",
                "Very Good",
                "Good",
                "Fair",
                "Poor",
            ],
        )

    def test_unknown_endpoint_returns_404(self):
        response = self.client.get("/api/v1/unknown")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()

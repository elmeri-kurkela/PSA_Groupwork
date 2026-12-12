
import unittest

from comic_catalogue.application.list_conditions import ListConditions


class TestListConditions(unittest.TestCase):

    def test_returns_all_conditions_in_order(self):
        use_case = ListConditions()

        result = use_case.execute()

        expected_conditions = [
            "Mint",
            "Near Mint",
            "Very Fine",
            "Fine",
            "Very Good",
            "Good",
            "Fair",
            "Poor",
        ]

        self.assertEqual(result, expected_conditions)


if __name__ == "__main__":
    unittest.main()

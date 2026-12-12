# Testing Documentation

## 1. Overview

Testing is used to verify that the application behaves as expected and that its main functions work correctly.

The Secondhand Comic Bookstore Backend uses unit testing and API integration testing. Python's built-in `unittest` framework is used to implement and execute the tests.

## 2. Testing Tools

The project uses the following testing tools:

- **Python unittest:** Used to create and run unit tests.
- **unittest.mock:** Used to create mock objects and isolate application components during unit testing.
- **FastAPI TestClient:** Used to send HTTP requests to the API and check the responses.
- **SQLAlchemy:** Used by the application for database connectivity.

## 3. Unit Testing

Unit tests verify individual application use cases independently.

The implemented unit tests cover the following functionality:

| Test file | Functionality tested |
|---|---|
| test_get_comic.py | Retrieving a comic and handling a comic that does not exist. |
| test_list_comics.py | Retrieving comics and passing optional search filters. |
| test_list_genres.py | Returning the available comic genres. |
| test_list_conditions.py | Returning comic conditions in the correct order. |
| test_place_order.py | Validating and successfully placing orders. |
| test_cancel_order.py | Cancelling an order and handling missing orders. |
| test_get_order.py | Retrieving an order and handling missing orders. |

These tests check expected results, error handling, repository interactions and order-related operations.

## 4. API Integration Testing

API integration tests are implemented in `test_catalogue_api.py`.

FastAPI TestClient is used to send HTTP requests to the application and verify the responses.

The following API scenarios are covered:

| Endpoint | Expected result |
|---|---|
| GET /api/v1/genres | Returns the list of genres with HTTP 200. |
| GET /api/v1/conditions | Returns the list of conditions with HTTP 200. |
| GET /api/v1/unknown | Returns HTTP 404 for an unknown endpoint. |

These tests verify that the API routes return the expected HTTP status codes and response data.

## 5. Running the Tests

Run the commands from the main project directory.

First, configure the Python import path in PowerShell:

```powershell
$env:PYTHONPATH="src"
```

Unit tests can be executed individually. For example:

```powershell
python .\tests\test_get_comic.py
python .\tests\test_list_comics.py
python .\tests\test_list_genres.py
python .\tests\test_list_conditions.py
python .\tests\test_place_order.py
python .\tests\test_cancel_order.py
python .\tests\test_get_order.py
```

To execute the API integration tests, use a temporary SQLite database URL:

```powershell
$env:DATABASE_URL="sqlite://"
python .\tests\test_catalogue_api.py
```

The temporary URL allows the application to load for these catalogue API tests. The tested genre and condition endpoints do not access the database.

## 6. Test Results

The implemented tests were executed individually.

- Unit tests: 13 passed.
- API integration tests: 3 passed.
- Total: 16 tests passed.

The results confirm that the tested application use cases and catalogue API endpoints behaved as expected during execution.

## 7. Testing Scope and Limitations

The current tests cover selected application use cases and catalogue API endpoints.

Further testing can be carried out for database integration, comic catalogue API operations, ordering API endpoints and additional error scenarios.

The current test results should not be interpreted as complete validation of every application feature.

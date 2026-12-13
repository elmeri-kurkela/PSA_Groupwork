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

API integration tests are implemented using FastAPI TestClient. They verify the API routes, response data and HTTP status codes.

### 4.1 Catalogue API Tests

The catalogue API tests are implemented in `test_catalogue_api.py`.

The following scenarios are covered:

| Endpoint | Expected result |
|---|---|
| GET /api/v1/genres | Returns the list of genres with HTTP 200. |
| GET /api/v1/conditions | Returns the list of conditions with HTTP 200. |
| GET /api/v1/unknown | Returns HTTP 404 for an unknown endpoint. |

### 4.2 Ordering API Tests

The ordering API tests are implemented in `test_ordering_api.py`.

The following scenarios are covered:

| Endpoint / Scenario | Expected result |
|---|---|
| POST /api/v1/orders | Successfully places an order with HTTP 201. |
| GET /api/v1/orders/{order_id} | Retrieves an existing order with HTTP 200. |
| DELETE /api/v1/orders/{order_id} | Successfully cancels an order with HTTP 204. |
| GET /api/v1/orders/{order_id} | Returns HTTP 404 when the order does not exist. |
| Empty comic list | Returns HTTP 422. |
| Duplicate comic IDs | Returns HTTP 422. |
| Unavailable comic | Returns HTTP 409. |
| Missing comic | Returns HTTP 404. |

The ordering API tests use mocked application use cases to verify the HTTP routes and error handlers without requiring actual database operations.

## 5. Running the Tests

Run the commands from the main project directory.

First, configure the Python import path in PowerShell:

```powershell
$env:PYTHONPATH="src"
```

Unit tests can be executed individually:

```powershell
python .\tests\test_get_comic.py
python .\tests\test_list_comics.py
python .\tests\test_list_genres.py
python .\tests\test_list_conditions.py
python .\tests\test_place_order.py
python .\tests\test_cancel_order.py
python .\tests\test_get_order.py
```

To execute the catalogue API integration tests, use a temporary SQLite database URL:

```powershell
$env:DATABASE_URL="sqlite://"
python .\tests\test_catalogue_api.py
```

To execute the ordering API integration tests, use:

```powershell
$env:DATABASE_URL="sqlite://"
python .\tests\test_ordering_api.py
```

The temporary database URL allows the application to load for these API tests. The catalogue API tests for genres and conditions do not access the database. The ordering API tests use mocked application use cases and do not perform actual database operations.

### 5.1 Running the Complete Test Suite

To execute all unit and API integration tests together, configure the Python import path and temporary database URL in PowerShell:

```powershell
$env:PYTHONPATH="src"
$env:DATABASE_URL="sqlite://"
```

Run the following command from the main project directory:

```powershell
python -m unittest discover -s tests -v
```

This command discovers and executes all test files in the `tests` directory.

## 6. Test Results

The implemented tests were executed individually and together using unittest discovery.

- Unit tests: 13 passed.
- Catalogue API integration tests: 3 passed.
- Ordering API integration tests: 8 passed.
- **Total: 24 tests passed.**

The complete test suite was executed successfully, with all 24 tests passing and no failures or errors.

The results confirm that the tested application use cases, API routes and error-handling scenarios behaved as expected during execution.

## 7. Testing Scope and Limitations

The current tests cover selected application use cases, catalogue API endpoints and ordering API endpoints.

The API integration tests use mocked application use cases for the ordering endpoints. Therefore, they verify route behaviour and HTTP error handling but do not validate actual database transactions or complete end-to-end ordering operations.

Further testing can be carried out for database integration, additional comic catalogue API operations and other application scenarios.

The current test results should not be interpreted as complete validation of every application feature.

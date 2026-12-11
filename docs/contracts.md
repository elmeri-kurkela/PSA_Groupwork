# Contracts

This document defines what the API layer expects from the Application and Domain layers. If code is changed to differ from this document, update this document as well.

## Use cases

Each is a class with one `execute` method.

- `ListComics.execute(genre, condition, is_available, title_query)` -> list of Comic
- `GetComic.execute(comic_id)` -> Comic (raises ComicNotFoundError)
- `PlaceOrder.execute(comic_ids)` -> Order (raises ComicNotFoundError, ComicUnavailableError, DuplicateComicIdError, EmptyOrderError)
- `GetOrder.execute(order_id)` -> Order (raises OrderNotFoundError)
- `CancelOrder.execute(order_id)` -> nothing (raises OrderNotFoundError)
- `GetOrder.execute(order_id)` -> Order (raises OrderNotFoundError)
- `CancelOrder.execute(order_id)` -> nothing (raises OrderNotFoundError)

`PlaceOrder` requires at least one comic ID and rejects repeated IDs. Repeated IDs are invalid input and map to HTTP 422; a comic that exists but is no longer available maps to HTTP 409. `CancelOrder` deletes the order and releases its comics within one transaction. Cancelling an unknown or already-cancelled order raises `OrderNotFoundError` and maps to HTTP 404.

## Entities

- Comic: id (int), title, genre, condition, description, price (Decimal), is_available (bool). Ordering treats availability as a capability and does not depend on the catalogue persistence model.
- Order: id (UUID), items (list of OrderItem)
- OrderItem: comic_id (int), title

## Ordering application boundary

- `ComicAvailability.reserve_available(comic_ids)` -> list of `ComicForOrder` (comic ID and title), or raises the documented missing/unavailable comic errors. Reservation is all-or-nothing.
- `ComicAvailability.release(comic_ids)` -> nothing; marks those comics available again.
- Both operations participate in the caller's transaction and must not commit or roll it back. The infrastructure adapter is responsible for connecting this port to the catalogue's `is_available` persistence field.
- `OrderRepository` adds, finds, and deletes orders within the current transaction. `get_by_id` returns `None` when no order exists.
- `OrderingUnitOfWork` provides the order repository and comic availability port, and commits their changes together. It rolls back on workflow errors or when no commit occurs. The request-scoped database dependency owns and closes the session after the request.

`ComicAvailability` is an Ordering Application port. Ordering depends on this interface rather than the Catalogue repository or SQLAlchemy model, keeping the business modules separate while allowing order records and inventory updates to share one transaction.

## Errors and HTTP status

- ComicNotFoundError -> 404
- OrderNotFoundError -> 404
- ComicUnavailableError -> 409
- DuplicateComicIdError -> 422
- EmptyOrderError -> 422

# Contracts

This document defines what the API layer expects from the Application and Domain layers. If code is changed to differ from this document, update this document as well.

## Use cases

Each is a class with one `execute` method.

- `ListComics.execute(genre, condition, is_available, title_query)` -> list of Comic
- `PlaceOrder.execute(comic_ids)` -> Order (raises ComicNotFoundError, ComicUnavailableError)
- `GetOrder.execute(order_id)` -> Order (raises OrderNotFoundError)
- `CancelOrder.execute(order_id)` -> nothing (raises OrderNotFoundError)

## Entities

- Comic: id (int), title, genre, condition, description, price (Decimal), is_available (bool)
- Order: id (UUID), items (list of OrderItem)
- OrderItem: comic_id (int), title

## Errors and HTTP status

- ComicNotFoundError -> 404
- OrderNotFoundError -> 404
- ComicUnavailableError -> 409

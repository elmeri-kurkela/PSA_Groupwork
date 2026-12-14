# Maps ordering domain errors to HTTP responses.
# Use cases raise domain errors (defined in ordering/domain/errors.py).
# The handlers here turn them into status codes, so routes contain no
# error handling code and the domain layer knows nothing about HTTP.

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from ordering.domain.errors import (
    ComicNotFoundError,
    ComicUnavailableError,
    DuplicateComicIdError,
    EmptyOrderError,
    OrderNotFoundError,
)


def register_error_handlers(app: FastAPI) -> None:
    # Called once from main.py, after the app is created.
    @app.exception_handler(OrderNotFoundError)
    async def order_not_found(request: Request, exc: OrderNotFoundError)-> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": "Order not found"},
        )

    @app.exception_handler(ComicNotFoundError)
    async def comic_not_found(request: Request, exc: ComicNotFoundError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": "Comic not found"},
        )

    @app.exception_handler(ComicUnavailableError)
    async def comic_unavailable(request: Request, exc: ComicUnavailableError) -> JSONResponse:
        # Raised by PlaceOrder when at least one comic has already been ordered.
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"detail": "One or more comics are no longer available"},
        )

    @app.exception_handler(DuplicateComicIdError)
    async def duplicate_comic_id(request: Request, exc: DuplicateComicIdError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={"detail": "A comic ID may only appear once in an order"},
        )

    @app.exception_handler(EmptyOrderError)
    async def empty_order(request: Request, exc: EmptyOrderError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={"detail": "An order must contain at least one comic ID"},
        )

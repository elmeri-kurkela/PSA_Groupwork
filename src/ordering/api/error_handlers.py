# Maps ordering domain errors to HTTP responses.
# Use cases raise domain errors (defined in ordering/domain/errors.py).
# The handlers here turn them into status codes, so routes contain no
# error handling code and the domain layer knows nothing about HTTP.

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from ordering.domain.errors import ComicUnavailableError, OrderNotFoundError


def register_error_handlers(app: FastAPI) -> None:
    # Called once from main.py, after the app is created.
    @app.exception_handler(OrderNotFoundError)
    async def order_not_found(request: Request, exc: OrderNotFoundError):
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": "Order not found"},
            )

    @app.exception_handler(ComicUnavailableError)
    async def comic_unavailable(request: Request, exc: ComicUnavailableError):
        # Raised by PlaceOrder when at least one comic has already been ordered.
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
            content={"detail": "One or more comics are no longer available"},
        )
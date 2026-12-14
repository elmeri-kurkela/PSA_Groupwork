# Maps catalogue domain errors to HTTP responses.
# Use cases raise domain errors (defined in comic_catalogue/domain/errors.py).
# The handlers here turn them into status codes, so routes contain no
# error handling code and the domain layer knows nothing about HTTP.

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from comic_catalogue.domain.errors import ComicNotFoundError


def register_error_handlers(app: FastAPI) -> None:
    # Called once from main.py, after app is created.
    @app.exception_handler(ComicNotFoundError)
    async def comic_not_found_handler(request: Request, exc: ComicNotFoundError) -> JSONResponse:
        # Raised by GetComic / PlaceOrder.
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": "Comic not found"},
        )
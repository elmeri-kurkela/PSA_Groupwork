"""Transaction boundary used by ordering application workflows."""

from types import TracebackType
from typing import Protocol

from ordering.application.ports.comic_availability import ComicAvailability
from ordering.application.ports.order_repository import OrderRepository


class OrderingUnitOfWork(Protocol):
    """Expose ordering operations that share one transaction.

    Implementations roll back when the context exits with an exception or
    without an explicit commit. The request-scoped database dependency owns
    session cleanup. ``commit`` is explicit so a use case commits only after
    every related operation succeeds.
    """

    orders: OrderRepository
    comic_availability: ComicAvailability

    def __enter__(self) -> "OrderingUnitOfWork":
        ...

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        ...

    def commit(self) -> None:
        """Commit all changes made through this unit of work."""
        ...

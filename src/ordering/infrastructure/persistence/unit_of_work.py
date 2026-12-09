"""SQLAlchemy unit of work for atomic order and inventory changes."""

from types import TracebackType
from typing import Self

from sqlalchemy.orm import Session

from ordering.application.ports.comic_availability import ComicAvailability
from ordering.application.ports.order_repository import OrderRepository
from ordering.infrastructure.persistence.repositories import SqlAlchemyOrderRepository


class SqlAlchemyOrderingUnitOfWork:
    def __init__(self, session: Session, comic_availability: ComicAvailability):
        self._session = session
        self.orders: OrderRepository = SqlAlchemyOrderRepository(session)
        self.comic_availability = comic_availability
        self._committed = False

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        try:
            if exc_type is not None or not self._committed:
                self._session.rollback()
        finally:
            self._session.close()

    def commit(self) -> None:
        self._session.commit()
        self._committed = True

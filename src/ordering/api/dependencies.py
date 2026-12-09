"""FastAPI providers for ordering use cases and their shared database session."""

from collections.abc import Callable

from fastapi import Depends
from sqlalchemy.orm import Session

from ordering.application.cancel_order import CancelOrder
from ordering.application.get_order import GetOrder
from ordering.application.place_order import PlaceOrder
from ordering.application.ports.unit_of_work import OrderingUnitOfWork
from ordering.infrastructure.persistence.unit_of_work import (
    SqlAlchemyOrderingUnitOfWork,
)
from comic_catalogue.infrastructure.persistence.ordering_comic_availability import (
    SqlAlchemyComicAvailability,
)
from shared.database.database import get_db


def get_ordering_unit_of_work_factory(
    db: Session = Depends(get_db),
) -> Callable[[], OrderingUnitOfWork]:
    """Build units of work whose adapters share this request's session."""
    comic_availability = SqlAlchemyComicAvailability(db)

    def create_unit_of_work() -> OrderingUnitOfWork:
        return SqlAlchemyOrderingUnitOfWork(db, comic_availability)

    return create_unit_of_work


def get_place_order(
    unit_of_work_factory: Callable[[], OrderingUnitOfWork] = Depends(
        get_ordering_unit_of_work_factory
    ),
) -> PlaceOrder:
    return PlaceOrder(unit_of_work_factory)


def get_get_order(
    unit_of_work_factory: Callable[[], OrderingUnitOfWork] = Depends(
        get_ordering_unit_of_work_factory
    ),
) -> GetOrder:
    return GetOrder(unit_of_work_factory)


def get_cancel_order(
    unit_of_work_factory: Callable[[], OrderingUnitOfWork] = Depends(
        get_ordering_unit_of_work_factory
    ),
) -> CancelOrder:
    return CancelOrder(unit_of_work_factory)

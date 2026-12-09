"""Use case for reserving comics and creating an order."""

from typing import Callable, Sequence

from ordering.application.ports.unit_of_work import OrderingUnitOfWork
from ordering.domain.entities.order import Order, OrderItem
from ordering.domain.errors import DuplicateComicIdError, EmptyOrderError


class PlaceOrder:
    def __init__(self, unit_of_work_factory: Callable[[], OrderingUnitOfWork]):
        self._unit_of_work_factory = unit_of_work_factory

    def execute(self, comic_ids: Sequence[int]) -> Order:
        requested_ids = list(comic_ids)
        if not requested_ids:
            raise EmptyOrderError("An order must contain at least one comic")
        if len(requested_ids) != len(set(requested_ids)):
            raise DuplicateComicIdError("An order cannot contain duplicate comic IDs")

        with self._unit_of_work_factory() as unit_of_work:
            reserved_comics = unit_of_work.comic_availability.reserve_available(
                requested_ids
            )
            order = Order.create(
                [OrderItem(comic_id=comic.comic_id, title=comic.title)
                 for comic in reserved_comics]
            )
            unit_of_work.orders.add(order)
            unit_of_work.commit()
            return order

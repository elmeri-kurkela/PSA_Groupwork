"""Use case for cancelling an order and releasing its comics."""

from typing import Callable
from uuid import UUID

from ordering.application.ports.unit_of_work import OrderingUnitOfWork
from ordering.domain.errors import OrderNotFoundError


class CancelOrder:
    def __init__(self, unit_of_work_factory: Callable[[], OrderingUnitOfWork]):
        self._unit_of_work_factory = unit_of_work_factory

    def execute(self, order_id: UUID) -> None:
        with self._unit_of_work_factory() as unit_of_work:
            order = unit_of_work.orders.get_by_id(order_id)
            if order is None:
                raise OrderNotFoundError(f"Order {order_id} was not found")

            comic_ids = [item.comic_id for item in order.items]
            unit_of_work.comic_availability.release(comic_ids)
            unit_of_work.orders.delete(order_id)
            unit_of_work.commit()

"""Use case for retrieving an order by its guest UUID."""

from typing import Callable
from uuid import UUID

from ordering.application.ports.unit_of_work import OrderingUnitOfWork
from ordering.domain.entities.order import Order
from ordering.domain.errors import OrderNotFoundError


class GetOrder:
    def __init__(self, unit_of_work_factory: Callable[[], OrderingUnitOfWork]):
        self._unit_of_work_factory = unit_of_work_factory

    def execute(self, order_id: UUID) -> Order:
        with self._unit_of_work_factory() as unit_of_work:
            order = unit_of_work.orders.get_by_id(order_id)
            if order is None:
                raise OrderNotFoundError(f"Order {order_id} was not found")
            return order

"""Persistence operations required by ordering use cases."""

from typing import Protocol
from uuid import UUID

from ordering.domain.entities.order import Order


class OrderRepository(Protocol):
    """Store and retrieve orders without exposing persistence details."""

    def add(self, order: Order) -> None:
        """Add a new order to the current transaction."""
        ...

    def get_by_id(self, order_id: UUID) -> Order | None:
        """Return an order, or ``None`` if the UUID is unknown."""
        ...

    def delete(self, order_id: UUID) -> None:
        """Delete an order from the current transaction."""
        ...

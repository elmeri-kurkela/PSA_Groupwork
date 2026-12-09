"""Ordering persistence repositories."""

from ordering.infrastructure.persistence.repositories.order_repository import (
    SqlAlchemyOrderRepository,
)

__all__ = ["SqlAlchemyOrderRepository"]

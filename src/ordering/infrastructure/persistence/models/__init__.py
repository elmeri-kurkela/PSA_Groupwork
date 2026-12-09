"""Ordering persistence models registered with shared SQLAlchemy metadata."""

from ordering.infrastructure.persistence.models.order_item_model import OrderItemModel
from ordering.infrastructure.persistence.models.order_model import OrderModel

__all__ = ["OrderItemModel", "OrderModel"]

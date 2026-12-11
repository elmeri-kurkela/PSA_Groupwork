"""SQLAlchemy implementation of the ordering repository port."""

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ordering.application.ports.order_repository import OrderRepository
from ordering.domain.entities.order import Order, OrderItem
from ordering.infrastructure.persistence.models import OrderItemModel, OrderModel


class SqlAlchemyOrderRepository(OrderRepository):
    def __init__(self, session: Session):
        self._session = session

    def add(self, order: Order) -> None:
        model = OrderModel(
            id=order.id,
            items=[
                OrderItemModel(comic_id=item.comic_id, title=item.title)
                for item in order.items
            ],
        )
        self._session.add(model)

    def get_by_id(self, order_id: UUID) -> Order | None:
        statement = (
            select(OrderModel)
            .options(selectinload(OrderModel.items))
            .where(OrderModel.id == order_id)
        )
        model = self._session.scalar(statement)
        if model is None:
            return None

        return Order(
            id=model.id,
            items=[
                OrderItem(comic_id=item.comic_id, title=item.title)
                for item in model.items
            ],
        )

    def delete(self, order_id: UUID) -> None:
        model = self._session.get(OrderModel, order_id)
        if model is not None:
            self._session.delete(model)

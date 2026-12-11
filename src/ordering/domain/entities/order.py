"""Order entities and their framework-independent creation rules."""

from dataclasses import dataclass
from typing import Sequence
from uuid import UUID, uuid4

from ordering.domain.errors import DuplicateComicIdError


@dataclass(frozen=True)
class OrderItem:
    """Snapshot of a comic included in an order."""

    comic_id: int
    title: str


@dataclass
class Order:
    """An order identified by a guest-accessible UUID."""

    id: UUID
    items: list[OrderItem]

    @classmethod
    def create(cls, items: Sequence[OrderItem]) -> "Order":
        """Create an order with a new UUID, rejecting repeated comic IDs."""
        item_list = list(items)
        comic_ids = [item.comic_id for item in item_list]
        if len(comic_ids) != len(set(comic_ids)):
            raise DuplicateComicIdError("An order cannot contain duplicate comic IDs")

        return cls(id=uuid4(), items=item_list)

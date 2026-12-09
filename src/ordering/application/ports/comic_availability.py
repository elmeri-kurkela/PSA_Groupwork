"""Application boundary for reserving and releasing catalogue comics."""

from dataclasses import dataclass
from typing import Protocol, Sequence


@dataclass(frozen=True)
class ComicForOrder:
    """Catalogue details needed to create an order item snapshot."""

    comic_id: int
    title: str


class ComicAvailability(Protocol):
    """Operations Ordering needs from the comic catalogue.

    Implementations must participate in the caller's database transaction and
    must not commit or roll back it. ``reserve_available`` is all-or-nothing:
    it returns a snapshot for every requested comic or raises an error without
    leaving any comic reserved.
    """

    def reserve_available(self, comic_ids: Sequence[int]) -> list[ComicForOrder]:
        """Reserve available comics and return their IDs and titles."""
        ...

    def release(self, comic_ids: Sequence[int]) -> None:
        """Make the given comics available again within the current transaction."""
        ...

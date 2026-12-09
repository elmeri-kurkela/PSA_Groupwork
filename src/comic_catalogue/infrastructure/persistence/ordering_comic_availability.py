"""Ordering port adapter backed by the comic catalogue's SQLAlchemy model."""

from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from ordering.application.ports.comic_availability import (
    ComicAvailability,
    ComicForOrder,
)
from ordering.domain.errors import ComicNotFoundError, ComicUnavailableError
from comic_catalogue.infrastructure.persistence.models import ComicModel


class SqlAlchemyComicAvailability(ComicAvailability):
    """Implement Ordering's availability port inside the caller's transaction."""

    def __init__(self, session: Session):
        self._session = session

    def reserve_available(self, comic_ids: Sequence[int]) -> list[ComicForOrder]:
        requested_ids = list(comic_ids)
        if not requested_ids:
            return []

        # Acquire locks in a stable order so overlapping requests follow the
        # same lock sequence and are less likely to deadlock.
        lock_ids = sorted(set(requested_ids))
        comics = self._session.scalars(
            select(ComicModel)
            .where(ComicModel.id.in_(lock_ids))
            .order_by(ComicModel.id)
            .with_for_update()
        ).all()
        comics_by_id = {comic.id: comic for comic in comics}

        missing_ids = set(lock_ids) - comics_by_id.keys()
        if missing_ids:
            raise ComicNotFoundError(f"Comics not found: {sorted(missing_ids)}")

        unavailable_ids = [
            comic_id
            for comic_id in requested_ids
            if not comics_by_id[comic_id].is_available
        ]
        if unavailable_ids:
            raise ComicUnavailableError(
                f"Comics are unavailable: {sorted(unavailable_ids)}"
            )

        # Do not mutate inventory until every requested row passed validation.
        for comic_id in lock_ids:
            comics_by_id[comic_id].is_available = False

        return [
            ComicForOrder(comic_id=comic_id, title=comics_by_id[comic_id].title)
            for comic_id in requested_ids
        ]

    def release(self, comic_ids: Sequence[int]) -> None:
        requested_ids = set(comic_ids)
        if not requested_ids:
            return

        comics = self._session.scalars(
            select(ComicModel).where(ComicModel.id.in_(requested_ids))
        ).all()
        for comic in comics:
            comic.is_available = True

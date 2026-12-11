"""Use case for retrieving one comic by its id."""

from comic_catalogue.domain.entities.comic import Comic
from comic_catalogue.domain.errors import ComicNotFoundError
from comic_catalogue.domain.repositories.comic_repository import ComicRepository


class GetComic:
    def __init__(self, comic_repository: ComicRepository) -> None:
        self._comic_repository = comic_repository

    def execute(self, comic_id: int) -> Comic:
        comic = self._comic_repository.get_by_id(comic_id)
        if comic is None:
            raise ComicNotFoundError(f"Comic {comic_id} was not found")
        return comic
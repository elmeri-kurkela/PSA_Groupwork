"""Use case for listing comics with optional filters."""

from comic_catalogue.domain.entities.comic import Comic
from comic_catalogue.domain.repositories.comic_repository import ComicRepository
from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre


class ListComics:
    def __init__(self, comic_repository: ComicRepository) -> None:
        self._comic_repository = comic_repository

    def execute(
        self,
        genre: Genre | None = None,
        condition: Condition | None = None,
        is_available: bool | None = None,
        title_query: str | None = None,
    ) -> list[Comic]:
        return self._comic_repository.list(
            genre=genre,
            condition=condition,
            is_available=is_available,
            title_query=title_query,
        )
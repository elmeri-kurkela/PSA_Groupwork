from abc import ABC, abstractmethod

from comic_catalogue.domain.entities.comic import Comic
from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre


class ComicRepository(ABC):
    """Port: what the application needs from comic storage."""

    @abstractmethod
    def list(
        self,
        genre: Genre | None = None,
        condition: Condition | None = None,
        is_available: bool | None = None,
        title_query: str | None = None,
    ) -> list[Comic]: ...

    @abstractmethod
    def get_by_id(self, comic_id: int) -> Comic | None: ...
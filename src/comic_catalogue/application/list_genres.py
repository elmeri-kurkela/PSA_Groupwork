"""Use case for listing all comic genres."""

from comic_catalogue.domain.value_objects.genre import Genre


class ListGenres:
    def execute(self) -> list[str]:
        return [genre.value for genre in Genre]
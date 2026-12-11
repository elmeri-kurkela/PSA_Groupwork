"""SQLAlchemy implementation of the comic catalogue repository port."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from comic_catalogue.domain.entities.comic import Comic
from comic_catalogue.domain.repositories.comic_repository import ComicRepository
from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre
from comic_catalogue.infrastructure.persistence.models import ComicModel


class SqlAlchemyComicRepository(ComicRepository):
    """Read comics from PostgreSQL and return them as domain entities."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def list(
        self,
        genre: Genre | None = None,
        condition: Condition | None = None,
        is_available: bool | None = None,
        title_query: str | None = None,
    ) -> list[Comic]:
        statement = select(ComicModel)

        if genre is not None:
            statement = statement.where(ComicModel.genre == genre)
        if condition is not None:
            statement = statement.where(ComicModel.condition == condition)
        if is_available is not None:
            statement = statement.where(ComicModel.is_available == is_available)
        if title_query is not None and title_query.strip():
            statement = statement.where(
                ComicModel.title.ilike(f"%{title_query.strip()}%")
            )

        statement = statement.order_by(ComicModel.id)
        models = self._session.scalars(statement).all()
        return [self._to_entity(model) for model in models]

    def get_by_id(self, comic_id: int) -> Comic | None:
        model = self._session.get(ComicModel, comic_id)
        if model is None:
            return None
        return self._to_entity(model)

    @staticmethod
    def _to_entity(model: ComicModel) -> Comic:
        """Map the persistence model to the domain entity."""
        return Comic(
            id=model.id,
            title=model.title,
            genre=model.genre,
            condition=model.condition,
            description=model.description,
            price=model.price,
            is_available=model.is_available,
        )
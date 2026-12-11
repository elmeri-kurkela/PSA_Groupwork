"""FastAPI providers for comic catalogue use cases."""

from fastapi import Depends
from sqlalchemy.orm import Session

from comic_catalogue.application.get_comic import GetComic
from comic_catalogue.application.list_comics import ListComics
from comic_catalogue.application.list_conditions import ListConditions
from comic_catalogue.application.list_genres import ListGenres
from comic_catalogue.domain.repositories.comic_repository import ComicRepository
from comic_catalogue.infrastructure.persistence.repositories.comic_repository import (
    SqlAlchemyComicRepository,
)
from shared.database.database import get_db


def get_comic_repository(db: Session = Depends(get_db)) -> ComicRepository:
    """Build the repository with this request's database session."""
    return SqlAlchemyComicRepository(db)


def get_list_comics(
    comic_repository: ComicRepository = Depends(get_comic_repository),
) -> ListComics:
    """Provide the ListComics use case for GET /api/v1/comics."""
    return ListComics(comic_repository)


def get_get_comic(
    comic_repository: ComicRepository = Depends(get_comic_repository),
) -> GetComic:
    """Provide the GetComic use case for GET /api/v1/comics/{comic_id}."""
    return GetComic(comic_repository)


def get_list_genres() -> ListGenres:
    """Provide the ListGenres use case for GET /api/v1/genres."""
    return ListGenres()


def get_list_conditions() -> ListConditions:
    """Provide the ListConditions use case for GET /api/v1/conditions."""
    return ListConditions()
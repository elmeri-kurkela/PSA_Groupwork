# Application entry point and composition root. It creates the app, groups all
# routes under /api/v1, registers the domain error handlers, and connects each
# use case that the API layer declares (api/dependencies.py) to its real
# implementation. It is the only file that knows both modules and the
# concrete infrastructure classes.

from collections.abc import Callable

from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from sqlalchemy import text
from sqlalchemy.orm import Session

from shared.database.database import get_db

from comic_catalogue.api import dependencies as catalogue_deps
from comic_catalogue.api.routes import router as catalogue_router
from comic_catalogue.api.error_handlers import (
    register_error_handlers as register_catalogue_errors,
)
from comic_catalogue.application.get_comic import GetComic
from comic_catalogue.application.list_comics import ListComics
from comic_catalogue.domain.repositories.comic_repository import ComicRepository
from comic_catalogue.infrastructure.persistence.ordering_comic_availability import (
    SqlAlchemyComicAvailability,
)
from comic_catalogue.infrastructure.persistence.repositories.comic_repository import (
    SqlAlchemyComicRepository,
)

from ordering.api import dependencies as ordering_deps
from ordering.api.routes import router as ordering_router
from ordering.api.error_handlers import (
    register_error_handlers as register_ordering_errors,
)
from ordering.application.cancel_order import CancelOrder
from ordering.application.get_order import GetOrder
from ordering.application.place_order import PlaceOrder
from ordering.application.ports.unit_of_work import OrderingUnitOfWork
from ordering.infrastructure.persistence.unit_of_work import (
    SqlAlchemyOrderingUnitOfWork,
)


app = FastAPI(
    title="Secondhand Comic Bookstore API",
    description="REST API for a secondhand comic bookstore",
    version="1.0.0",
)

api_v1 = APIRouter(prefix="/api/v1")


@api_v1.get("/health")
def health_check(db: Session = Depends(get_db)) -> dict[str, str]:
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection unavailable",
        )


api_v1.include_router(catalogue_router)
api_v1.include_router(ordering_router)

app.include_router(api_v1)

register_catalogue_errors(app)
register_ordering_errors(app)


# Composition root: catalogue

def comic_repository(db: Session = Depends(get_db)) -> ComicRepository:
    return SqlAlchemyComicRepository(db)


def build_list_comics(
    repository: ComicRepository = Depends(comic_repository),
) -> ListComics:
    return ListComics(repository)


def build_get_comic(
    repository: ComicRepository = Depends(comic_repository),
) -> GetComic:
    return GetComic(repository)


# Composition root: ordering

def ordering_unit_of_work_factory(
    db: Session = Depends(get_db),
) -> Callable[[], OrderingUnitOfWork]:
    comic_availability = SqlAlchemyComicAvailability(db)

    def create_unit_of_work() -> OrderingUnitOfWork:
        return SqlAlchemyOrderingUnitOfWork(db, comic_availability)

    return create_unit_of_work


def build_place_order(
    factory: Callable[[], OrderingUnitOfWork] = Depends(ordering_unit_of_work_factory),
) -> PlaceOrder:
    return PlaceOrder(factory)


def build_get_order(
    factory: Callable[[], OrderingUnitOfWork] = Depends(ordering_unit_of_work_factory),
) -> GetOrder:
    return GetOrder(factory)


def build_cancel_order(
    factory: Callable[[], OrderingUnitOfWork] = Depends(ordering_unit_of_work_factory),
) -> CancelOrder:
    return CancelOrder(factory)


# Connect each declaration in the API layer to its implementation.
app.dependency_overrides[catalogue_deps.get_list_comics] = build_list_comics
app.dependency_overrides[catalogue_deps.get_get_comic] = build_get_comic
app.dependency_overrides[ordering_deps.get_place_order] = build_place_order
app.dependency_overrides[ordering_deps.get_get_order] = build_get_order
app.dependency_overrides[ordering_deps.get_cancel_order] = build_cancel_order
# HTTP routes for the comic catalogue.
# Routes contain no busines logic:
# Filtering, availability rules and "not found" decisions
# belong to the Application and Domain layers.

from fastapi import APIRouter, Depends

from comic_catalogue.api.dependencies import (
    get_get_comic,
    get_list_comics,
    get_list_conditions,
    get_list_genres
)
from comic_catalogue.api.schemas import ComicResponse, ErrorResponse
from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre

# The /api/v1 prefix is added in main.py, 
# so everything here will start at /comics
router = APIRouter(tags=["catalogue"])

@router.get("/comics", response_model=list[ComicResponse])
def list_comics(
    genre: Genre | None = None,
    condition: Condition | None = None,
    is_available: bool | None = None,
    q: str | None = None,
    use_case=Depends(get_list_comics),
):
    # List comics. All query parameters are optional.
    # q searches the title.
    return use_case.execute(
        genre=genre,
        condition=condition,
        is_available=is_available,
        title_query=q)

@router.get(
        "/comics/{comic_id}",
        response_model=ComicResponse,
        responses={404: {"model": ErrorResponse, "description": "Comic not found"}})
def get_comic(comic_id: int, use_case=Depends(get_get_comic)):
    # Get one comic with condition and availability.
    return use_case.execute(comic_id)

@router.get("/genres", response_model=list[str])
def list_genres(use_case=Depends(get_list_genres)):
    # List all genres
    return use_case.execute()

@router.get("/conditions", response_model=list[str])
def list_conditions(use_case=Depends(get_list_conditions)):
    # List all conditions
    return use_case.execute()
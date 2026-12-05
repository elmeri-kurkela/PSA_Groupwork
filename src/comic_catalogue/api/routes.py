# HTTP routes for the comic catalogue.
# Routes contain no busines logic:
# Filtering, availability rules and "not found" decisions
# belong to the Application and Domain layers.

from fastapi import APIRouter, Depends
from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre
from comic_catalogue.api.dependencies import get_get_comic, get_list_comics
from comic_catalogue.api.schemas import ComicResponse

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
        
@router.get("/comics/{comic_id}", response_model=ComicResponse)
def get_comic(comic_id: int, use_case=Depends(get_get_comic)):
    # Get one comic with condition and availability.
    return use_case.execute(comic_id)
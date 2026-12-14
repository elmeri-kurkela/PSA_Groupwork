# API schemas for the comic catalogue
from decimal import Decimal

from pydantic import BaseModel, ConfigDict

from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre


class ComicResponse(BaseModel):
    # One comic as returned by GET /api/v1/comics or /comics/{id}.
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    genre: Genre
    condition: Condition
    description: str
    price: Decimal
    is_available: bool

class ErrorResponse(BaseModel):
    detail: str
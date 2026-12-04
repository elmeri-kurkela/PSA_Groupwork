# API schemas for the comic catalogue
from pydantic import BaseModel, ConfigDict


class ComicResponse(BaseModel):
    # One comic as returned by GET /api/v1/comics or /comics/{id}.
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    genre: str
    condition: str
    available: bool
from dataclasses import dataclass
from decimal import Decimal

from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre

@dataclass
class Comic:
    id: int | None
    title: str
    genre: Genre
    condition: Condition
    description: str
    price: Decimal
    is_available: bool = True
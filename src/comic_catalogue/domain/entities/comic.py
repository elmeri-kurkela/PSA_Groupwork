from dataclasses import dataclass
from decimal import Decimal

from comic_catalogue.domain.errors import (
    ComicAlreadyAvailableError,
    ComicUnavailableError,
    InvalidComicError,
)
from comic_catalogue.domain.value_objects.condition import Condition
from comic_catalogue.domain.value_objects.genre import Genre

TITLE_MAX_LENGTH = 255
PRICE_MAX_DECIMAL_PLACES = 2
PRICE_MAX = Decimal("99999999.99")  # matches Numeric(10, 2) in the database


@dataclass
class Comic:
    """A secondhand comic book offered for sale."""

    id: int | None
    title: str
    genre: Genre
    condition: Condition
    description: str
    price: Decimal
    is_available: bool = True

    def __post_init__(self) -> None:
        self._validate_id()
        self._validate_title()
        self._validate_genre_and_condition()
        self._validate_description()
        self._validate_price()
        self._validate_is_available()

    # Availability rules 
    def mark_as_sold(self) -> None:
        """Mark the comic as sold. A sold comic cannot be sold again."""
        if not self.is_available:
            raise ComicUnavailableError(f"Comic {self.id} is already sold")
        self.is_available = False

    def mark_as_available(self) -> None:
        """Make a sold comic available again, e.g. when an order is cancelled."""
        if self.is_available:
            raise ComicAlreadyAvailableError(f"Comic {self.id} is already available")
        self.is_available = True

    # Validation 
    def _validate_id(self) -> None:
        if self.id is None:
            return
        if isinstance(self.id, bool) or not isinstance(self.id, int) or self.id <= 0:
            raise InvalidComicError("Comic id must be a positive integer or None")

    def _validate_title(self) -> None:
        if not isinstance(self.title, str) or not self.title.strip():
            raise InvalidComicError("Title must not be empty")
        self.title = self.title.strip()
        if len(self.title) > TITLE_MAX_LENGTH:
            raise InvalidComicError(f"Title must be at most {TITLE_MAX_LENGTH} characters")

    def _validate_genre_and_condition(self) -> None:
        if not isinstance(self.genre, Genre):
            raise InvalidComicError("Genre must be a Genre value")
        if not isinstance(self.condition, Condition):
            raise InvalidComicError("Condition must be a Condition value")

    def _validate_description(self) -> None:
        if not isinstance(self.description, str):
            raise InvalidComicError("Description must be text")

    def _validate_price(self) -> None:
        if not isinstance(self.price, Decimal) or not self.price.is_finite():
            raise InvalidComicError("Price must be a finite Decimal")
        if self.price <= 0:
            raise InvalidComicError("Price must be greater than zero")
        if self.price > PRICE_MAX:
            raise InvalidComicError(f"Price must be at most {PRICE_MAX}")
        exponent = self.price.as_tuple().exponent
        if isinstance(exponent, int) and exponent < -PRICE_MAX_DECIMAL_PLACES:
            raise InvalidComicError("Price must have at most two decimal places")

    def _validate_is_available(self) -> None:
        if not isinstance(self.is_available, bool):
            raise InvalidComicError("is_available must be True or False")
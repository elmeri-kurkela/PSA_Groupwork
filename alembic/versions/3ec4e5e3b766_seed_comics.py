"""seed comics

Revision ID: 3ec4e5e3b766
Revises: f3c9b8e2714a
Create Date: 2026-12-11 22:41:25.569648

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from decimal import Decimal


# revision identifiers, used by Alembic.
revision: str = '3ec4e5e3b766'
down_revision: Union[str, Sequence[str], None] = 'f3c9b8e2714a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


# Lightweight table description for data migrations.
# Do not import ComicModel here: migrations must keep working
# even if the model changes later.
comics_table = sa.table(
    "comics",
    sa.column("title", sa.String),
    sa.column("genre", sa.String),
    sa.column("condition", sa.String),
    sa.column("description", sa.Text),
    sa.column("price", sa.Numeric(10, 2)),
    sa.column("is_available", sa.Boolean),
)

SEED_COMICS = [
    {
        "title": "Batman: Year One",
        "genre": "Superhero",
        "condition": "Near Mint",
        "description": "Bruce Wayne's first year as Batman in Gotham City.",
        "price": Decimal("24.99"),
        "is_available": True,
    },
    {
        "title": "Batman: The Long Halloween",
        "genre": "Superhero",
        "condition": "Very Fine",
        "description": "A year-long mystery about a killer who strikes on holidays.",
        "price": Decimal("19.50"),
        "is_available": True,
    },
    {
        "title": "Watchmen",
        "genre": "Drama",
        "condition": "Fine",
        "description": "Retired heroes investigate the murder of one of their own.",
        "price": Decimal("29.00"),
        "is_available": True,
    },
    {
        "title": "Saga Volume 1",
        "genre": "Science Fiction",
        "condition": "Mint",
        "description": "Two lovers from warring worlds try to raise their child.",
        "price": Decimal("14.99"),
        "is_available": True,
    },
    {
        "title": "Bone: Out from Boneville",
        "genre": "Adventure",
        "condition": "Very Good",
        "description": "Three cousins get lost in a mysterious valley.",
        "price": Decimal("9.99"),
        "is_available": True,
    },
    {
        "title": "Sandman: Preludes and Nocturnes",
        "genre": "Fantasy",
        "condition": "Good",
        "description": "The Lord of Dreams escapes captivity and rebuilds his realm.",
        "price": Decimal("17.25"),
        "is_available": True,
    },
    {
        "title": "Locke and Key: Welcome to Lovecraft",
        "genre": "Horror",
        "condition": "Near Mint",
        "description": "Siblings find magical keys in their family's old house.",
        "price": Decimal("16.00"),
        "is_available": True,
    },
    {
        "title": "Scott Pilgrim's Precious Little Life",
        "genre": "Comedy",
        "condition": "Fair",
        "description": "A slacker must defeat his girlfriend's seven evil exes.",
        "price": Decimal("7.50"),
        "is_available": True,
    },
    {
        "title": "Akira Volume 1",
        "genre": "Action",
        "condition": "Poor",
        "description": "Biker gangs and secret experiments in Neo-Tokyo.",
        "price": Decimal("5.00"),
        "is_available": True,
    },
    {
        "title": "The Amazing Spider-Man #300",
        "genre": "Superhero",
        "condition": "Very Fine",
        "description": "First full appearance of Venom.",
        "price": Decimal("120.00"),
        "is_available": False,
    },
]


def upgrade() -> None:
    """Insert sample comics for development and the demo."""
    op.bulk_insert(comics_table, SEED_COMICS)


def downgrade() -> None:
    """Remove only the sample comics inserted by upgrade."""
    seed_titles = [comic["title"] for comic in SEED_COMICS]
    op.execute(comics_table.delete().where(comics_table.c.title.in_(seed_titles)))
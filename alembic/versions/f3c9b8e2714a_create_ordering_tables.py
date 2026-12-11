"""create ordering tables

Revision ID: f3c9b8e2714a
Revises: dc83e11f3c8a
Create Date: 2026-12-09

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "f3c9b8e2714a"
down_revision: Union[str, Sequence[str], None] = "dc83e11f3c8a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create order and order-item persistence tables."""
    op.create_table(
        "orders",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_table(
        "order_items",
        sa.Column("order_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("comic_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.ForeignKeyConstraint(
            ["order_id"], ["orders.id"], ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("order_id", "comic_id"),
    )


def downgrade() -> None:
    """Drop order items before their parent orders."""
    op.drop_table("order_items")
    op.drop_table("orders")

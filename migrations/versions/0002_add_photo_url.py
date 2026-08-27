"""Add photo_url to contacts.

Revision ID: 0002_add_photo_url
Revises: 0001_baseline
"""
from collections.abc import Sequence

from alembic import op
import sqlalchemy as sa

revision: str = "0002_add_photo_url"
down_revision: str | Sequence[str] | None = "0001_baseline"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    with op.batch_alter_table("contacts") as batch_op:
        batch_op.add_column(sa.Column("photo_url", sa.Text(), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table("contacts") as batch_op:
        batch_op.drop_column("photo_url")

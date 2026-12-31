"""drop phone

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-31 17:00:02.195619

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0002'
down_revision: Union[str, Sequence[str], None] = '0001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_column("users", "phone")

def downgrade() -> None:
    op.add_column("users", sa.Column("phone", sa.Text))

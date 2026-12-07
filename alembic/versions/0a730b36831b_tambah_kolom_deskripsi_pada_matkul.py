"""tambah kolom deskripsi pada matkul

Revision ID: 0a730b36831b
Revises: ccfeab78a271
Create Date: 2026-12-07 11:09:13.023579

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '0a730b36831b'
down_revision: Union[str, Sequence[str], None] = 'ccfeab78a271'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('matkul', 'deskripsi')
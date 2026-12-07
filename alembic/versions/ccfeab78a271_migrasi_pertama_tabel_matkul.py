"""migrasi pertama tabel matkul

Revision ID: ccfeab78a271
Revises: 
Create Date: 2026-12-07 11:01:31.602443

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ccfeab78a271'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "matkul",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("kode", sa.String(length=20), nullable=False, unique=True),
        sa.Column("nama", sa.String(length=120), nullable=False),
        sa.Column("sks", sa.Integer(), nullable=False),
    )

def downgrade() -> None:
    op.drop_table("matkul")

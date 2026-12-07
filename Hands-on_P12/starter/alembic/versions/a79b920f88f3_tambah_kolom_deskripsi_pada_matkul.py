"""tambah kolom deskripsi pada matkul

Revision ID: a79b920f88f3
Revises: b842b3add474
Create Date: 2026-12-07 17:13:49.626714

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a79b920f88f3'
down_revision: Union[str, Sequence[str], None] = 'b842b3add474'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Hasil autogenerate juga memuat DROP TABLE krs dan mahasiswa, karena
    # kedua tabel itu tidak punya class di models.py. Bagian itu dibuang
    # agar data tidak hilang; yang dipakai hanya penambahan kolom.
    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('matkul', 'deskripsi')

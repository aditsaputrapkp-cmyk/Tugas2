"""buat tabel matkul

Revision ID: b842b3add474
Revises:
Create Date: 2026-12-07 17:01:46.884088

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'b842b3add474'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Hasil autogenerate hanya berisi DROP TABLE mahasiswa dan krs, karena
    # models.py baru memuat class Matkul. Bagian itu dibuang dan diganti
    # dengan pembuatan tabel matkul, sesuai yang diminta soal.
    op.create_table(
        'matkul',
        sa.Column('id', sa.INTEGER(), autoincrement=True, nullable=False),
        sa.Column('kode', sa.VARCHAR(length=12), autoincrement=False, nullable=False),
        sa.Column('nama', sa.TEXT(), autoincrement=False, nullable=False),
        sa.Column('sks', sa.INTEGER(), autoincrement=False, nullable=False),
        sa.PrimaryKeyConstraint('id', name=op.f('matkul_pkey')),
        sa.UniqueConstraint('kode', name=op.f('matkul_kode_key')),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table('matkul')

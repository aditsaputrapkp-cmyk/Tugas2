"""buat tabel kategori dan item

Revision ID: ab3a7d6f5280
Revises:
Create Date: 2026-12-07 18:15:46.822748

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ab3a7d6f5280'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        'kategori',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('nama', sa.String(length=50), nullable=False),
        sa.Column('deskripsi', sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('nama'),
    )
    op.create_table(
        'item',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('judul', sa.String(length=100), nullable=False),
        sa.Column('kategori_id', sa.Integer(), nullable=False),
        sa.Column('nama_latin', sa.String(length=100), nullable=True),
        sa.Column('frekuensi_siram', sa.String(length=30), nullable=True),
        sa.Column('kebutuhan_cahaya', sa.String(length=10), nullable=False),
        # timezone=True supaya menjadi TIMESTAMPTZ, bukan TIMESTAMP biasa.
        sa.Column(
            'dibuat_pada',
            sa.DateTime(timezone=True),
            server_default=sa.text('now()'),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(['kategori_id'], ['kategori.id'], ondelete='RESTRICT'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('judul'),
    )

    # Dua CHECK constraint di bawah ini TIDAK dihasilkan autogenerate;
    # Alembic memang tidak membandingkan CHECK constraint. Ditulis manual
    # agar hasil migrasi sama persis dengan schema.sql.
    op.create_check_constraint(
        'item_judul_check',
        'item',
        'length(trim(judul)) >= 3',
    )
    op.create_check_constraint(
        'item_kebutuhan_cahaya_check',
        'item',
        "kebutuhan_cahaya IN ('teduh', 'sedang', 'penuh')",
    )

    op.create_index('idx_item_kategori', 'item', ['kategori_id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index('idx_item_kategori', table_name='item')
    op.drop_table('item')
    op.drop_table('kategori')

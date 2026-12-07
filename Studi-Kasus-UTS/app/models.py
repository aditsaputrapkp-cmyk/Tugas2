from datetime import datetime

from sqlalchemy import ForeignKey, Index, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


# Class ini memetakan tabel "kategori" yang dibuat schema.sql.
class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Sisi "satu": satu kategori punya banyak item.
    items: Mapped[list["Item"]] = relationship(back_populates="kategori")


# Class ini memetakan tabel "item" yang dibuat schema.sql.
class Item(Base):
    __tablename__ = "item"

    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(100), unique=True)
    # Foreign key ke kategori.id, dengan ON DELETE RESTRICT di database.
    kategori_id: Mapped[int] = mapped_column(
        ForeignKey("kategori.id", ondelete="RESTRICT")
    )
    nama_latin: Mapped[str | None] = mapped_column(String(100), nullable=True)
    frekuensi_siram: Mapped[str | None] = mapped_column(String(30), nullable=True)
    kebutuhan_cahaya: Mapped[str] = mapped_column(String(10))
    dibuat_pada: Mapped[datetime] = mapped_column(server_default=func.now())

    # Sisi "banyak": tiap item menunjuk satu kategori.
    kategori: Mapped["Kategori"] = relationship(back_populates="items")

    # Index pada foreign key, sama dengan yang dibuat schema.sql.
    __table_args__ = (Index("idx_item_kategori", "kategori_id"),)

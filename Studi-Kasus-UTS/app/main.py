from datetime import datetime
from typing import Annotated, Literal

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Item, Kategori

app = FastAPI(title="API Koleksi Tanaman Hias")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = Annotated[Session, Depends(get_db)]


# ---------------------------------------------------------------------
# Model masukan: bentuk data yang diterima server, sekaligus aturannya.
# Aturan di sini mencerminkan constraint di schema.sql, supaya pengguna
# API mendapat pesan 422 yang jelas sebelum database menolak.
# ---------------------------------------------------------------------
class KategoriIn(BaseModel):
    nama: str = Field(min_length=2, max_length=50)
    deskripsi: str | None = None


class ItemIn(BaseModel):
    judul: str = Field(min_length=3, max_length=100)
    kategori_id: int = Field(gt=0)
    nama_latin: str | None = Field(default=None, max_length=100)
    frekuensi_siram: str | None = Field(default=None, max_length=30)
    kebutuhan_cahaya: Literal["teduh", "sedang", "penuh"]


# ---------------------------------------------------------------------
# Model keluaran: mewarisi aturan masukan, lalu menambah id.
# ---------------------------------------------------------------------
class KategoriOut(KategoriIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


class ItemOut(ItemIn):
    model_config = ConfigDict(from_attributes=True)

    id: int
    dibuat_pada: datetime
    # Nama kategori ikut dikirim supaya frontend tidak perlu JOIN sendiri.
    kategori: KategoriOut


# ---------------------------------------------------------------------
# Endpoint kategori
# ---------------------------------------------------------------------
@app.get("/kategori", response_model=list[KategoriOut])
def daftar_kategori(db: DB):
    return db.scalars(select(Kategori).order_by(Kategori.nama)).all()


@app.post("/kategori", response_model=KategoriOut, status_code=201)
def tambah_kategori(k: KategoriIn, db: DB):
    baru = Kategori(**k.model_dump())
    db.add(baru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Nama kategori sudah ada")
    db.refresh(baru)
    return baru


# ---------------------------------------------------------------------
# Endpoint item
# ---------------------------------------------------------------------
@app.get("/item", response_model=list[ItemOut])
def daftar_item(db: DB, kategori_id: int | None = None):
    # Parameter opsional: /item?kategori_id=1 menyaring per kategori.
    stmt = select(Item).order_by(Item.judul)
    if kategori_id is not None:
        stmt = stmt.where(Item.kategori_id == kategori_id)
    return db.scalars(stmt).all()


@app.get("/item/{item_id}", response_model=ItemOut)
def detail_item(item_id: int, db: DB):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(404, "Item tidak ditemukan")
    return item


@app.post("/item", response_model=ItemOut, status_code=201)
def tambah_item(i: ItemIn, db: DB):
    # Cek kategori dulu agar pesannya jelas (400), bukan 500 dari foreign key.
    if db.get(Kategori, i.kategori_id) is None:
        raise HTTPException(400, "Kategori tidak ditemukan")

    baru = Item(**i.model_dump())
    db.add(baru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Judul item sudah ada")
    db.refresh(baru)
    return baru


@app.put("/item/{item_id}", response_model=ItemOut)
def ubah_item(item_id: int, i: ItemIn, db: DB):
    # PUT = ganti seluruh isi item, jadi body-nya sama lengkap dengan POST.
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(404, "Item tidak ditemukan")

    if db.get(Kategori, i.kategori_id) is None:
        raise HTTPException(400, "Kategori tidak ditemukan")

    for kolom, nilai in i.model_dump().items():
        setattr(item, kolom, nilai)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Judul item sudah ada")
    db.refresh(item)
    return item


@app.delete("/item/{item_id}", status_code=204)
def hapus_item(item_id: int, db: DB):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(404, "Item tidak ditemukan")
    db.delete(item)
    db.commit()


# ---------------------------------------------------------------------
# Statistik: jumlah item per kategori.
# Ini pengganti items.reduce(...) di Statistik.jsx.
# ---------------------------------------------------------------------
class StatistikOut(BaseModel):
    kategori: str
    jumlah: int


@app.get("/statistik", response_model=list[StatistikOut])
def statistik(db: DB):
    # GROUP BY di database, bukan di browser.
    stmt = (
        select(Kategori.nama, func.count(Item.id))
        .outerjoin(Item, Item.kategori_id == Kategori.id)
        .group_by(Kategori.id, Kategori.nama)
        .order_by(func.count(Item.id).desc(), Kategori.nama)
    )
    return [
        StatistikOut(kategori=nama, jumlah=jumlah) for nama, jumlah in db.execute(stmt)
    ]

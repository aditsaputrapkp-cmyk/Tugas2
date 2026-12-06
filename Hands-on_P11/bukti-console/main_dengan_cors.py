"""Salinan main.py P11 DENGAN CORSMiddleware untuk http://localhost:3000.

Isi CORSMiddleware sama persis dengan yang sudah di-commit di
Hands-on_P11/starter/main.py (commit 4b7fc7e).
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API KRS (dengan CORS)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


@app.get("/matkul")
def daftar_matkul(sks: int | None = None, batas: int | None = None):
    hasil = DATA if sks is None else [m for m in DATA if m["sks"] == sks]
    if batas is not None:
        hasil = hasil[:batas]
    return hasil

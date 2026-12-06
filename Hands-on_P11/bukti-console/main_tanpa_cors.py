"""Salinan main.py P11 TANPA CORSMiddleware, khusus untuk soal 4 (keadaan 'sebelum CORS').

Hanya menambah GET /matkul supaya halaman Next.js punya alamat yang benar-benar
dipanggil; selebihnya sama dengan starter/main.py.
"""

from fastapi import FastAPI

app = FastAPI(title="API KRS (tanpa CORS)")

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

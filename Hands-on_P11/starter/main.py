from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

# A = digit terakhir NIM (NIM 124140078 -> A = 8); kalau 0 pakai 5.
A = 8
BATAS = 5 + A  # 13

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA: list[dict] = [
    {"id": 1, "kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"id": 2, "kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"id": 3, "kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"id": 4, "kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


# Model masukan: bentuk data yang diterima server, sekaligus aturannya.
class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


# Model keluaran: mewarisi aturan MatkulIn, lalu menambah id.
class MatkulOut(MatkulIn):
    id: int


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


# TODO: GET /halo/{nama} yang membalas pesan sapaan
@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS."}


# TODO 1: GET /matkul dengan query sks (opsional) dan batas (bawaan 5 + A)
@app.get("/matkul", response_model=list[MatkulOut])
def daftar(sks: int | None = None, batas: int = BATAS):
    hasil = [m for m in DATA if sks is None or m["sks"] == sks]
    return hasil[:batas]


# TODO 2: GET /matkul/{kode}, 404 bila tidak ada
@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail(kode: str):
    for m in DATA:
        if m["kode"] == kode:
            return m
    raise HTTPException(status_code=404, detail=f"Matkul {kode} tidak ditemukan")


# TODO 3: model MatkulIn dan POST /matkul (201, 409 bila kode sudah ada)
@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah(m: MatkulIn):
    if any(d["kode"] == m.kode for d in DATA):
        raise HTTPException(
            status_code=409, detail=f"Matkul dengan kode {m.kode} sudah ada"
        )
    # id baru diambil dari yang terbesar + 1 agar tidak bentrok setelah DELETE.
    id_baru = max((d["id"] for d in DATA), default=0) + 1
    baru = {"id": id_baru, **m.model_dump()}
    DATA.append(baru)
    return baru


# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204)
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah(kode: str, m: MatkulIn):
    for d in DATA:
        if d["kode"] == kode:
            # Kode baru tidak boleh bentrok dengan matkul lain.
            if m.kode != kode and any(x["kode"] == m.kode for x in DATA):
                raise HTTPException(
                    status_code=409, detail=f"Matkul dengan kode {m.kode} sudah ada"
                )
            d.update(m.model_dump())
            return d
    raise HTTPException(status_code=404, detail=f"Matkul {kode} tidak ditemukan")


@app.delete("/matkul/{kode}", status_code=204)
def hapus(kode: str):
    for i, d in enumerate(DATA):
        if d["kode"] == kode:
            DATA.pop(i)
            return
    raise HTTPException(status_code=404, detail=f"Matkul {kode} tidak ditemukan")


# TODO tingkat 3: CORSMiddleware untuk http://localhost:3000

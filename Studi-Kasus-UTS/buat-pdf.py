# Menyusun berkas PDF jawaban Bagian 4 Studi Kasus UTS.
# Gaya mengikuti tulisan akademik: margin 3 cm, rata kanan-kiri, tanpa warna.
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image,
                                PageBreak, Table, TableStyle, KeepTogether)
from reportlab.lib.utils import ImageReader

BASE = r"D:\Project\PAW_124140078\Studi-Kasus-UTS"
OUT = os.path.join(BASE, "124140078_TUGAS3_PEMWEB.pdf")
SS = os.path.join(BASE, "screenshots")
DOCS = os.path.join(BASE, "docs")
TEMP = os.path.join(DOCS, "_temp")
os.makedirs(TEMP, exist_ok=True)

HITAM = colors.black
ABU = colors.HexColor("#444444")
GARIS = colors.HexColor("#888888")

# ------------------------------------------------------------------ gaya teks
judul = ParagraphStyle("judul", fontName="Times-Bold", fontSize=18, leading=23,
                       alignment=TA_CENTER, spaceAfter=6)
subjudul = ParagraphStyle("subjudul", fontName="Times-Roman", fontSize=12.5,
                          leading=17, alignment=TA_CENTER, spaceAfter=4)
h1 = ParagraphStyle("h1", fontName="Times-Bold", fontSize=13.5, leading=18,
                    spaceBefore=16, spaceAfter=8, textColor=HITAM)
h2 = ParagraphStyle("h2", fontName="Times-Bold", fontSize=11.5, leading=16,
                    spaceBefore=10, spaceAfter=4, textColor=HITAM)
body = ParagraphStyle("body", fontName="Times-Roman", fontSize=11.5, leading=18,
                      alignment=TA_JUSTIFY, spaceAfter=7, firstLineIndent=0)
# Versi rapat untuk bagian ringkasan agar tidak menyisakan banyak ruang kosong.
h2_rapat = ParagraphStyle("h2_rapat", parent=h2, spaceBefore=6, spaceAfter=1)
body_rapat = ParagraphStyle("body_rapat", parent=body, leading=16, spaceAfter=3)
h1_rapat = ParagraphStyle("h1_rapat", parent=h1, spaceBefore=10, spaceAfter=6)
isi_tabel = ParagraphStyle("isi_tabel", fontName="Times-Roman", fontSize=10.5,
                           leading=14, alignment=TA_LEFT)
isi_tabel_b = ParagraphStyle("isi_tabel_b", fontName="Times-Bold", fontSize=10.5,
                             leading=14, alignment=TA_LEFT)
kode = ParagraphStyle("kode", fontName="Courier", fontSize=9, leading=12.5,
                      leftIndent=14, spaceAfter=3, alignment=TA_LEFT)
ket_gambar = ParagraphStyle("ket", fontName="Times-Italic", fontSize=9.5,
                            leading=13, alignment=TA_CENTER, spaceBefore=4,
                            spaceAfter=10, textColor=HITAM)

# --------------------------------------------------------- gaya halaman cover
cover_judul = ParagraphStyle("cover_judul", fontName="Times-Bold", fontSize=15,
                             leading=20, alignment=TA_CENTER, spaceAfter=0)
cover_sub = ParagraphStyle("cover_sub", fontName="Times-Bold", fontSize=12.5,
                           leading=17.5, alignment=TA_CENTER, spaceAfter=0)
cover_penyusun = ParagraphStyle("cover_penyusun", fontName="Times-Roman",
                                fontSize=12, leading=16, alignment=TA_CENTER)
cover_kolom_b = ParagraphStyle("cover_kolom_b", fontName="Times-Bold", fontSize=12,
                               leading=16, alignment=TA_LEFT)
cover_akhir = ParagraphStyle("cover_akhir", fontName="Times-Bold", fontSize=13,
                             leading=18, alignment=TA_CENTER, spaceAfter=0)


def potong(path, bagian=None):
    """Potong tepi gambar yang berwarna seragam supaya tidak ada ruang kosong."""
    from PIL import Image as PILImage, ImageChops
    if not os.path.exists(path):
        return path
    im = PILImage.open(path).convert("RGB")
    if bagian:
        w, h = im.size
        a, b = bagian
        im = im.crop((0, int(h * a), w, int(h * b)))
    w, h = im.size
    bg = im.getpixel((4, h - 4))
    latar = PILImage.new("RGB", im.size, bg)
    kotak = ImageChops.difference(im, latar).getbbox()
    if not kotak:
        return path
    m = 10
    kotak = (max(0, kotak[0] - m), max(0, kotak[1] - m),
             min(w, kotak[2] + m), min(h, kotak[3] + m))
    if kotak == (0, 0, w, h) and not bagian:
        return path
    hasil = os.path.join(TEMP, "_potong_" + os.path.basename(path))
    im.crop(kotak).save(hasil)
    return hasil


def abu_abu(path):
    """Ubah gambar menjadi skala abu-abu supaya seluruh dokumen tanpa warna."""
    from PIL import Image as PILImage
    im = PILImage.open(path).convert("L").convert("RGB")
    hasil = os.path.join(TEMP, "_abu_" + os.path.basename(path))
    im.save(hasil)
    return hasil


def gambar(path, lebar=15 * cm, ket="", bagian=None):
    hasil = []
    if not os.path.exists(path):
        hasil.append(Paragraph(f"(gambar tidak ditemukan: {os.path.basename(path)})",
                               ket_gambar))
        return hasil
    # Gambar dipakai apa adanya, warna aslinya dipertahankan.
    path = potong(path, bagian)
    iw, ih = ImageReader(path).getSize()
    tinggi = lebar * ih / iw
    maks = 20.0 * cm
    if tinggi > maks:
        tinggi = maks
        lebar = tinggi * iw / ih
    img = Image(path, width=lebar, height=tinggi)
    img.hAlign = "CENTER"
    hasil.append(KeepTogether([img] + ([Spacer(1, 3),
                                        Paragraph(ket, ket_gambar)] if ket else [])))
    hasil.append(Spacer(1, 8))
    return hasil


def tabel(data, lebar, kepala=True, garis_dalam=True):
    t = Table(data, colWidths=lebar, hAlign="CENTER")
    gaya = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, GARIS),
    ]
    if kepala:
        gaya += [("LINEABOVE", (0, 0), (-1, 0), 0.8, HITAM),
                 ("LINEBELOW", (0, 0), (-1, 0), 0.8, HITAM)]
    else:
        gaya += [("LINEABOVE", (0, 0), (-1, 0), 0.8, HITAM)]
    if garis_dalam:
        gaya += [("INNERGRID", (0, 0), (-1, -1), 0.3, GARIS)]
    t.setStyle(TableStyle(gaya))
    return t


def kaki(canvas, doc):
    canvas.saveState()
    canvas.setFont("Times-Roman", 10)
    canvas.setFillColor(HITAM)
    canvas.drawCentredString(A4[0] / 2, 2.0 * cm, str(doc.page))
    canvas.restoreState()


doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=3 * cm, rightMargin=3 * cm,
    topMargin=3 * cm, bottomMargin=3 * cm,
    title="124140078_TUGAS3_PEMWEB",
    author="Adit Saputra",
    subject="Bagian 4 Studi Kasus: Website UTS dengan PostgreSQL",
)

isi = []

# ------------------------------------------------------------- halaman judul
isi.append(Spacer(1, 1.0 * cm))
isi.append(Paragraph("LAPORAN TUGAS 3 PEMROGRAMAN WEB", judul))
isi.append(Paragraph("Bagian 4 &mdash; Studi Kasus: Website UTS dengan PostgreSQL",
                     subjudul))
isi.append(Spacer(1, 1.2 * cm))

identitas = [
    [Paragraph("Nama", isi_tabel_b), Paragraph("Adit Saputra", isi_tabel)],
    [Paragraph("NIM", isi_tabel_b), Paragraph("124140078", isi_tabel)],
    [Paragraph("Kelas", isi_tabel_b), Paragraph("RA", isi_tabel)],
    [Paragraph("Tema Website UTS", isi_tabel_b),
     Paragraph("Koleksi Tanaman Hias", isi_tabel)],
    [Paragraph("Basis data", isi_tabel_b),
     Paragraph("uts_124140078 (PostgreSQL 18)", isi_tabel)],
    [Paragraph("Teknologi", isi_tabel_b),
     Paragraph("FastAPI, SQLAlchemy 2.0, Alembic, React", isi_tabel)],
]
isi.append(tabel(identitas, [4.6 * cm, 10.4 * cm], kepala=False))
isi.append(Spacer(1, 1.0 * cm))

isi.append(Paragraph("Tautan Repositori", h1))
repo = [
    [Paragraph("Backend dan basis data", isi_tabel_b),
     Paragraph('<a href="https://github.com/aditsaputrapkp-cmyk/Tugas2" '
               'color="black">github.com/aditsaputrapkp-cmyk/Tugas2</a>', isi_tabel)],
    [Paragraph("Website UTS", isi_tabel_b),
     Paragraph('<a href="https://github.com/aditsaputrapkp-cmyk/uts-paw" '
               'color="black">github.com/aditsaputrapkp-cmyk/uts-paw</a>', isi_tabel)],
    [Paragraph("Halaman situs", isi_tabel_b),
     Paragraph('<a href="https://aditsaputrapkp-cmyk.github.io/uts-paw/" '
               'color="black">aditsaputrapkp-cmyk.github.io/uts-paw</a>', isi_tabel)],
]
isi.append(tabel(repo, [4.6 * cm, 10.4 * cm], kepala=False))
isi.append(Spacer(1, 1.0 * cm))

isi.append(Paragraph("Isi Berkas", h1))
for baris in [
    "1. Diagram tabel kategori dan item",
    "2. Tangkapan halaman /docs",
    "3. Bukti data setelah restart",
    "4. Ringkasan pekerjaan",
]:
    isi.append(Paragraph(baris, ParagraphStyle("daftar", parent=body, spaceAfter=3,
                                               firstLineIndent=0, leftIndent=10)))

isi.append(PageBreak())

# --------------------------------------------------------------- 1. diagram
isi.append(Paragraph("1. Diagram Tabel", h1))
isi.append(Paragraph(
    "Basis data terdiri atas dua tabel. Tabel <b>kategori</b> menyimpan jenis tanaman, "
    "sedangkan tabel <b>item</b> menyimpan data tanaman dan merujuk kategori melalui "
    "kolom kategori_id. Hubungan keduanya satu ke banyak, yaitu satu kategori boleh "
    "memiliki banyak item, tetapi setiap item hanya menjadi anggota satu kategori. "
    "Kunci asing diberi aturan ON DELETE RESTRICT agar kategori yang masih dipakai "
    "tidak dapat dihapus, sehingga data tanaman tidak ikut hilang tanpa sengaja.", body))
isi += gambar(os.path.join(DOCS, "diagram-tabel.png"), lebar=15 * cm,
              ket="Gambar 1. Diagram relasi tabel kategori dan item.")
isi.append(Paragraph(
    "Aturan tambahan pada tabel item adalah CHECK (char_length(judul) &gt;= 3), "
    "CHECK (kebutuhan_cahaya IN ('teduh', 'sedang', 'penuh')), dan index "
    "idx_item_kategori pada kolom kategori_id.", body))

isi.append(Paragraph("Struktur Tabel", h2))
isi.append(Paragraph(
    "Tabel dibuat melalui berkas schema.sql, kemudian dicatat oleh Alembic sebagai "
    "revisi ab3a7d6f5280. Struktur berikut diambil langsung dari PostgreSQL dengan "
    "perintah \\d.", body))
isi.append(Paragraph(
    "kategori(id SERIAL PRIMARY KEY, nama VARCHAR(50) UNIQUE NOT NULL, "
    "deskripsi TEXT, dibuat_pada TIMESTAMPTZ DEFAULT now())", kode))
isi.append(Paragraph(
    "item(id SERIAL PRIMARY KEY, judul VARCHAR(100) UNIQUE NOT NULL, "
    "kategori_id INTEGER NOT NULL REFERENCES kategori(id) ON DELETE RESTRICT, "
    "nama_latin VARCHAR(100), frekuensi_siram VARCHAR(50), kebutuhan_cahaya "
    "VARCHAR(10) NOT NULL, dibuat_pada TIMESTAMPTZ DEFAULT now())", kode))
isi.append(Paragraph(
    "CHECK (char_length(judul) >= 3) dan CHECK (kebutuhan_cahaya IN "
    "('teduh','sedang','penuh')), serta INDEX idx_item_kategori (kategori_id)", kode))
isi.append(Spacer(1, 4))
isi += gambar(os.path.join(SS, "05-struktur-item.png"), lebar=13.5 * cm,
              ket="Gambar 2. Hasil perintah \\d item pada PostgreSQL.")

isi.append(PageBreak())

# ----------------------------------------------------------------- 2. /docs
isi.append(Paragraph("2. Tangkapan Halaman /docs", h1))
isi.append(Paragraph(
    "Dokumentasi otomatis FastAPI memuat delapan endpoint. Kategori memiliki endpoint "
    "GET dan POST. Item memiliki GET untuk daftar, POST untuk menambah, GET untuk "
    "detail, PUT untuk mengubah, dan DELETE untuk menghapus, sehingga CRUD item "
    "lengkap. Selain itu tersedia GET /statistik yang menghitung jumlah item pada "
    "setiap kategori.", body))
isi += gambar(os.path.join(SS, "07-docs-crud-lengkap.png"), lebar=11.5 * cm,
              ket="Gambar 3. Halaman /docs dengan seluruh endpoint termasuk PUT dan DELETE.")

isi.append(Paragraph("Bukti Pengujian Endpoint", h2))
isi.append(Paragraph(
    "Pengujian mencakup dua puluh skenario dan seluruhnya sesuai harapan. GET membalas "
    "200, GET dengan id yang tidak ada membalas 404, POST membalas 201, judul duplikat "
    "membalas 409, kategori yang tidak ada membalas 400, dan body yang tidak sah "
    "membalas 422. PUT membalas 200 dengan seluruh field berubah termasuk kategorinya, "
    "sedangkan DELETE membalas 204 dan 404 bila diulang. Tiga gambar berikut memperlihatkan "
    "contoh pemanggilan GET, PUT, dan DELETE pada halaman /docs.", body))

isi.append(PageBreak())

isi += gambar(os.path.join(SS, "02-get-item.png"), lebar=12 * cm, bagian=(0.11, 0.55),
              ket="Gambar 4. Pemanggilan GET /item beserta balasannya.")

isi += gambar(os.path.join(SS, "08-put-item.png"), lebar=12 * cm, bagian=(0.02, 0.56),
              ket="Gambar 5. Pengujian PUT /item/{item_id} pada halaman /docs.")

isi += gambar(os.path.join(SS, "09-delete-item.png"), lebar=12 * cm, bagian=(0.06, 0.60),
              ket="Gambar 6. Pengujian DELETE /item/{item_id} pada halaman /docs.")

# -------------------------------------------------------------- 3. restart
isi.append(Paragraph("3. Bukti Data Setelah Restart", h1))
isi.append(Paragraph(
    "Data disimpan di PostgreSQL, bukan di dalam proses Python. Karena itu data harus "
    "tetap ada walaupun API dimatikan lalu dinyalakan kembali. Pengujian dilakukan "
    "dengan mematikan proses uvicorn pada port 8000, memeriksa isi tabel langsung "
    "melalui psql, kemudian menyalakan ulang API dan memanggil endpointnya.", body))
isi += gambar(os.path.join(SS, "12-bukti-data-setelah-restart.png"), lebar=13.5 * cm,
              ket="Gambar 7. Data tetap empat kategori dan sepuluh item sebelum dan "
                  "sesudah API dinyalakan ulang.")

hasil = [
    [Paragraph("Tahap", isi_tabel_b), Paragraph("Hasil", isi_tabel_b)],
    [Paragraph("Port 8000 sebelum restart", isi_tabel),
     Paragraph("Tidak ada proses, API benar-benar mati", isi_tabel)],
    [Paragraph("Isi tabel saat API mati", isi_tabel),
     Paragraph("4 kategori dan 10 item", isi_tabel)],
    [Paragraph("Proses API setelah dinyalakan", isi_tabel),
     Paragraph("Proses baru berjalan dengan PID berbeda", isi_tabel)],
    [Paragraph("GET /item setelah restart", isi_tabel),
     Paragraph("HTTP 200 dengan 10 item", isi_tabel)],
    [Paragraph("GET /statistik setelah restart", isi_tabel),
     Paragraph("Daun 4, Bunga 2, Gantung 2, Sukulen 2", isi_tabel)],
]
t_hasil = tabel(hasil, [6.6 * cm, 8.4 * cm])
t_hasil.setStyle(TableStyle([
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
]))
isi.append(KeepTogether([
    Paragraph("Hasil Pengujian", h2),
    t_hasil,
    Spacer(1, 8),
    Paragraph(
        "Jumlah dan isi data sama persis sebelum dan sesudah restart. Hal ini menunjukkan "
        "penyimpanan benar-benar dilakukan oleh PostgreSQL dan proses API tidak menyimpan "
        "data di dalam memori.", body),
]))

# ------------------------------------------------------------- 4. ringkasan
isi.append(Paragraph("4. Ringkasan Pekerjaan", h1_rapat))
ringkas = [
    ("Perancangan tabel",
     "Dua tabel dengan relasi satu ke banyak, kunci asing ON DELETE RESTRICT, aturan "
     "UNIQUE pada judul item dan nama kategori, CHECK untuk panjang judul serta pilihan "
     "kebutuhan cahaya, dan index pada kolom kategori_id."),
    ("API FastAPI",
     "Delapan endpoint memakai SQLAlchemy 2.0 dengan sesi database per permintaan. "
     "Kode kesalahan dibedakan menjadi 400, 404, 409, dan 422 sesuai penyebabnya."),
    ("Migrasi Alembic",
     "Revisi ab3a7d6f5280 membuat kedua tabel. CHECK constraint dan kolom TIMESTAMPTZ "
     "ditulis manual karena tidak dihasilkan autogenerate. Migrasi diuji pada basis data "
     "terpisah melalui upgrade dan downgrade."),
    ("Website UTS memakai API",
     "Frontend tidak lagi memakai localStorage. Data diambil melalui fetch dari API, "
     "termasuk daftar kategori pada formulir tambah. Penambahan dan penghapusan item "
     "langsung tersimpan ke PostgreSQL."),
]
for judul_bagian, isi_bagian in ringkas:
    isi.append(Paragraph(judul_bagian, h2_rapat))
    isi.append(Paragraph(isi_bagian, body_rapat))

tautan_kecil = ParagraphStyle("tautan_kecil", fontName="Times-Roman", fontSize=7.8,
                              leading=9.5, textColor=HITAM)
commit = [
    [Paragraph("Pekerjaan", isi_tabel_b), Paragraph("Tautan commit", isi_tabel_b)],
    [Paragraph("1. Rancang tabel kategori dan item", isi_tabel),
     Paragraph('<a href="https://github.com/aditsaputrapkp-cmyk/Tugas2/commit/07614ac" '
               'color="black">github.com/aditsaputrapkp-cmyk/Tugas2/commit/07614ac</a>',
               tautan_kecil)],
    [Paragraph("2a. Endpoint PUT /item/{id}", isi_tabel),
     Paragraph('<a href="https://github.com/aditsaputrapkp-cmyk/Tugas2/commit/6aea45b" '
               'color="black">github.com/aditsaputrapkp-cmyk/Tugas2/commit/6aea45b</a>',
               tautan_kecil)],
    [Paragraph("2b. Alembic dan migrasi", isi_tabel),
     Paragraph('<a href="https://github.com/aditsaputrapkp-cmyk/Tugas2/commit/660bf84" '
               'color="black">github.com/aditsaputrapkp-cmyk/Tugas2/commit/660bf84</a>',
               tautan_kecil)],
    [Paragraph("3. Website UTS memakai fetch ke API", isi_tabel),
     Paragraph('<a href="https://github.com/aditsaputrapkp-cmyk/uts-paw/commit/bd6722f" '
               'color="black">github.com/aditsaputrapkp-cmyk/uts-paw/commit/bd6722f</a>',
               tautan_kecil)],
]
t_commit = tabel(commit, [6.6 * cm, 8.4 * cm])
t_commit.setStyle(TableStyle([
    ("TOPPADDING", (0, 0), (-1, -1), 2),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
]))
isi.append(KeepTogether([Paragraph("Daftar Commit", h2), t_commit]))

doc.build(isi, onFirstPage=kaki, onLaterPages=kaki)
print("tersimpan:", OUT)
print("ukuran:", round(os.path.getsize(OUT) / 1024, 1), "KB")

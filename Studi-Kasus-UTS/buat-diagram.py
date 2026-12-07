# Membuat diagram relasi tabel (ERD) sebagai PNG memakai Pillow.
# Tabel disusun vertikal supaya gambar tidak terlalu lebar dan hurufnya
# tetap terbaca setelah diperkecil dan dimasukkan ke berkas PDF.
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 900, 830
OUT = r"D:\Project\PAW_124140078\Studi-Kasus-UTS\docs\diagram-tabel.png"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

HITAM = (25, 25, 25)
ABU_MUDA = (240, 240, 240)
ABU = (70, 70, 70)
GARIS = (200, 200, 200)
FONT_DIR = r"C:\Windows\Fonts"


def font(nama, ukuran):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, nama), ukuran)
    except Exception:
        return ImageFont.load_default()


f_judul = font("segoeuib.ttf", 27)
f_kolom = font("segoeui.ttf", 23)
f_kolom_b = font("segoeuib.ttf", 23)
f_tipe = font("consola.ttf", 20)
f_ket = font("segoeuib.ttf", 18)
f_cat = font("segoeui.ttf", 21)

LEBAR = 760
X = (W - LEBAR) // 2
HEADER = 54
BARIS = 46


def kotak_tabel(y, judul, kolom):
    tinggi = HEADER + BARIS * len(kolom)

    d.rectangle([X + 5, y + 5, X + LEBAR + 5, y + tinggi + 5], fill=(212, 212, 212))
    d.rectangle([X, y, X + LEBAR, y + tinggi], fill="white", outline=HITAM, width=3)
    d.rectangle([X, y, X + LEBAR, y + HEADER], fill=HITAM, outline=HITAM, width=3)

    tw = d.textlength(judul, font=f_judul)
    d.text((X + (LEBAR - tw) / 2, y + 12), judul, font=f_judul, fill="white")

    for i, (nama, tipe, ket) in enumerate(kolom):
        by = y + HEADER + BARIS * i
        if i % 2 == 1:
            d.rectangle([X, by, X + LEBAR, by + BARIS], fill=ABU_MUDA)
        tebal = f_kolom_b if ket.startswith(("PK", "FK")) else f_kolom
        d.text((X + 16, by + 11), nama, font=tebal, fill="black")
        d.text((X + 290, by + 13), tipe, font=f_tipe, fill=ABU)
        if ket:
            kw = d.textlength(ket, font=f_ket)
            d.text((X + LEBAR - 16 - kw, by + 14), ket, font=f_ket, fill=HITAM)
        d.line([X, by, X + LEBAR, by], fill=GARIS, width=1)
    return tinggi


kategori_kolom = [
    ("id", "SERIAL", "PK"),
    ("nama", "VARCHAR(50)", "UNIQUE NOT NULL"),
    ("deskripsi", "TEXT", "NULL"),
    ("dibuat_pada", "TIMESTAMPTZ", "now()"),
]
Y1 = 30
t1 = kotak_tabel(Y1, "kategori", kategori_kolom)

Y2 = Y1 + t1 + 170
item_kolom = [
    ("id", "SERIAL", "PK"),
    ("judul", "VARCHAR(100)", "UNIQUE NOT NULL"),
    ("kategori_id", "INTEGER", "FK -> kategori.id"),
    ("nama_latin", "VARCHAR(100)", "NULL"),
    ("frekuensi_siram", "VARCHAR(50)", "NULL"),
    ("kebutuhan_cahaya", "VARCHAR(10)", "CHECK"),
    ("dibuat_pada", "TIMESTAMPTZ", "now()"),
]
t2 = kotak_tabel(Y2, "item", item_kolom)

# relasi kategori.id (bawah) -> item.kategori_id (atas), lewat sisi kiri
y_kat = Y1 + HEADER + BARIS // 2          # baris id di kategori
y_item = Y2 + HEADER + BARIS * 2 + BARIS // 2  # baris kategori_id di item

xk = X              # tepi kiri tabel kategori
xi = X              # tepi kiri tabel item
xl = X - 55         # jalur vertikal di kiri tabel

d.line([xk, y_kat, xl, y_kat], fill=ABU, width=3)
d.line([xl, y_kat, xl, y_item], fill=ABU, width=3)
d.line([xl, y_item, xi, y_item], fill=ABU, width=3)

d.text((xl + 10, y_kat - 40), "1", font=f_judul, fill=HITAM)
d.text((xl + 10, y_item - 40), "N", font=f_judul, fill=HITAM)

# Keterangan diletakkan di ruang antara kedua tabel.
t = "Relasi satu ke banyak"
tw = d.textlength(t, font=f_judul)
d.text((W / 2 - tw / 2, Y1 + t1 + 34), t, font=f_judul, fill=HITAM)
t = "satu kategori memiliki banyak item"
tw = d.textlength(t, font=f_cat)
d.text((W / 2 - tw / 2, Y1 + t1 + 72), t, font=f_cat, fill=ABU)
t = "item.kategori_id  ->  kategori.id"
tw = d.textlength(t, font=f_cat)
d.text((W / 2 - tw / 2, Y1 + t1 + 102), t, font=f_cat, fill=ABU)

img.save(OUT)
print("tersimpan:", OUT, img.size)

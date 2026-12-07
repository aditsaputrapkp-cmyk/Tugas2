# Studi Kasus UTS: Koleksi Tanaman Hias dengan PostgreSQL

Bagian 4 dari Hands-on Pertemuan 12: rancangan tabel `kategori` dan `item` untuk tema UTS, lengkap dengan tipe kolom dan constraint, lalu disambungkan ke API.

| Informasi | Detail |
| :--- | :--- |
| **Nama** | Adit Saputra |
| **NIM** | 124140078 |
| **Kelas** | RA |
| **Tema UTS** | Koleksi Tanaman Hias |
| **Repo UTS** | https://github.com/aditsaputrapkp-cmyk/uts-paw.git |

## Kenapa folder ini terpisah dari `Hands-on_P12`

`Hands-on_P12` berisi latihan KRS dengan database `krs_124140078`. Studi kasus ini memakai tema UTS (tanaman hias) dan database sendiri `uts_124140078`, supaya kedua latihan tidak bercampur.

Backend juga tidak bisa ditaruh di repo `uts-paw`, karena repo itu di-deploy ke GitHub Pages yang hanya menyajikan berkas statis. FastAPI butuh proses Python yang hidup, jadi dijalankan lokal.

## Rancangan basis data

Sebelumnya semua data ada dalam satu objek rata di `app/public/data/koleksi.json`:

```json
{
  "id": "1",
  "judul": "Lidah Buaya",
  "kategori": "Daun",
  "namaLatin": "Sansevieria trifasciata",
  "frekuensiSiram": "1x seminggu",
  "kebutuhanCahaya": "teduh"
}
```

Nama kategori ditulis ulang di setiap item, sehingga rawan salah ketik dan sulit diubah. Di sini kategori dipisah menjadi tabel sendiri:

```
kategori  1 ──── N  item
```

### Tabel `kategori`

| Kolom | Tipe | Constraint | Alasan |
| :--- | :--- | :--- | :--- |
| `id` | `SERIAL` | `PRIMARY KEY` | Kunci utama, diisi otomatis |
| `nama` | `VARCHAR(50)` | `NOT NULL`, `UNIQUE` | Mencegah "Daun" dan "daun" jadi dua kategori berbeda |
| `deskripsi` | `TEXT` | boleh kosong | Penjelasan singkat kategori |

### Tabel `item`

| Kolom | Tipe | Constraint | Alasan |
| :--- | :--- | :--- | :--- |
| `id` | `SERIAL` | `PRIMARY KEY` | Kunci utama |
| `judul` | `VARCHAR(100)` | `NOT NULL`, `UNIQUE`, `CHECK length(trim(judul)) >= 3` | Aturan minimal 3 karakter di `Tambah.jsx` dipindah ke database |
| `kategori_id` | `INT` | `NOT NULL`, `REFERENCES kategori(id) ON DELETE RESTRICT` | Menjaga integritas relasi |
| `nama_latin` | `VARCHAR(100)` | boleh kosong | Tidak semua tanaman punya nama latin yang diisi |
| `frekuensi_siram` | `VARCHAR(30)` | boleh kosong | Teks bebas, misal "1x seminggu" |
| `kebutuhan_cahaya` | `VARCHAR(10)` | `NOT NULL`, `CHECK IN ('teduh','sedang','penuh')` | Sama seperti `<select>` di `Tambah.jsx` |
| `dibuat_pada` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` | Untuk mengurutkan item terbaru |

Index tambahan `idx_item_kategori` pada `item(kategori_id)`, karena PostgreSQL tidak membuat index untuk foreign key secara otomatis padahal kolom itu dipakai setiap JOIN dan setiap pengecekan `ON DELETE RESTRICT`.

**Kenapa `RESTRICT`, bukan `CASCADE`:** kalau `CASCADE`, menghapus kategori "Daun" akan ikut menghapus 4 tanaman tanpa peringatan. Dengan `RESTRICT`, database menolak dan pengguna harus memindahkan atau menghapus itemnya dulu.

## Menjalankan

```powershell
# 1. buat database
psql -U postgres -c "CREATE DATABASE uts_124140078 OWNER postgres;"

# 2. buat tabel dan isi data awal
psql -U postgres -d uts_124140078 -f schema.sql
psql -U postgres -d uts_124140078 -f seed.sql

# 3. siapkan Python
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 4. salin .env.example menjadi .env, isi password sendiri
Copy-Item .env.example .env

# 5. jalankan API
.\.venv\Scripts\python.exe -m uvicorn app.main:app --port 8000
```

Dokumentasi interaktif ada di `http://127.0.0.1:8000/docs`.

## Endpoint

| Method | Path | Keterangan |
| :--- | :--- | :--- |
| `GET` | `/kategori` | Daftar kategori, urut nama |
| `POST` | `/kategori` | Tambah kategori, 409 bila nama sudah ada |
| `GET` | `/item` | Daftar item; `?kategori_id=1` untuk menyaring |
| `GET` | `/item/{id}` | Detail satu item, 404 bila tidak ada |
| `POST` | `/item` | Tambah item, 409 bila judul sudah ada, 400 bila kategori tidak ada |
| `PUT` | `/item/{id}` | Ubah seluruh isi item, 404 bila tidak ada, 409 bila judul bentrok |
| `DELETE` | `/item/{id}` | Hapus item, 404 bila tidak ada |
| `GET` | `/statistik` | Jumlah item per kategori (`GROUP BY` di database) |

## Migrasi Alembic

Skema juga tersedia sebagai migrasi Alembic, jadi tabel bisa dibuat ulang tanpa menjalankan `schema.sql`:

```powershell
.\.venv\Scripts\alembic.exe upgrade head      # buat tabel
.\.venv\Scripts\alembic.exe current           # cek revisi aktif
.\.venv\Scripts\alembic.exe downgrade -1      # batalkan migrasi terakhir
.\.venv\Scripts\alembic.exe history --verbose # daftar revisi
```

`alembic/env.py` membaca `DATABASE_URL` dari `.env`, sedangkan `sqlalchemy.url` di `alembic.ini` sengaja dikosongkan agar password tidak ikut ter-commit.

Dua hal yang **tidak** dihasilkan `--autogenerate` dan ditulis manual di berkas migrasi:

1. **`CHECK` constraint** — Alembic tidak membandingkan CHECK constraint, jadi `item_judul_check` dan `item_kebutuhan_cahaya_check` ditambahkan lewat `op.create_check_constraint`.
2. **`TIMESTAMPTZ`** — autogenerate menulis `sa.DateTime()` yang menjadi `TIMESTAMP` biasa. Diubah menjadi `sa.DateTime(timezone=True)` agar sesuai `schema.sql`.

Untuk database yang tabelnya sudah dibuat `schema.sql`, jalankan `alembic stamp ab3a7d6f5280` lebih dulu supaya Alembic tahu tabelnya sudah ada dan tidak mencoba membuat ulang.

## Berkas

| Berkas | Isi |
| :--- | :--- |
| `schema.sql` | `CREATE TABLE kategori` dan `item` beserta constraint dan index |
| `seed.sql` | 4 kategori dan 10 tanaman dari `koleksi.json` repo UTS |
| `uji-constraint.sql` | 8 perintah yang harus ditolak database, untuk membuktikan constraint bekerja |
| `query.sql` | Latihan JOIN, GROUP BY, HAVING, filter, pencarian, dan UPDATE dengan WHERE |
| `app/database.py` | `engine`, `Base`, `get_db()`; `DATABASE_URL` dibaca dari `.env` |
| `app/models.py` | Class `Kategori` dan `Item` beserta relasinya |
| `app/main.py` | Endpoint FastAPI |
| `alembic/env.py` | Membaca `DATABASE_URL` dari `.env`, `target_metadata = Base.metadata` |
| `alembic/versions/ab3a7d6f5280_*.py` | Migrasi pembuatan tabel `kategori` dan `item` |

## Keamanan password

`DATABASE_URL` hanya ada di `.env`, dan `.env` sudah masuk `.gitignore` di root repo:

```
.env
.env.*
!.env.example
```

Yang di-commit hanya `.env.example` berisi placeholder `PASSWORD_ANDA`.

## Konsep yang dipakai

- Normalisasi sederhana: kategori yang tadinya teks berulang menjadi tabel sendiri.
- Relasi satu-ke-banyak dengan foreign key dan `ON DELETE RESTRICT`.
- Constraint di level database (`NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY`), bukan hanya validasi di aplikasi.
- SQLAlchemy 2.0 dengan `Mapped`/`mapped_column` dan `relationship`.
- Pydantic `ConfigDict(from_attributes=True)` untuk membaca objek ORM.
- `GROUP BY` di database menggantikan perhitungan `items.reduce` di browser.

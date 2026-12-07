-- =====================================================================
-- Studi Kasus UTS: Koleksi Tanaman Hias
-- Adit Saputra / 124140078 / Kelas RA
--
-- Dua tabel berelasi:
--   kategori  1 --- N  item
--
-- Sebelumnya (app/public/data/koleksi.json di repo uts-paw) semua data
-- ada dalam satu objek rata: nama kategori ditulis ulang di setiap item.
-- Di sini kategori dipisah ke tabelnya sendiri, dan item menyimpan
-- kategori_id sebagai foreign key.
-- =====================================================================

DROP TABLE IF EXISTS item;
DROP TABLE IF EXISTS kategori;

-- ---------------------------------------------------------------------
-- Tabel kategori
-- ---------------------------------------------------------------------
CREATE TABLE kategori (
  id        SERIAL PRIMARY KEY,
  nama      VARCHAR(50)  NOT NULL UNIQUE,
  deskripsi TEXT
);

-- ---------------------------------------------------------------------
-- Tabel item (tanaman)
--
-- Constraint yang dipakai:
--   PRIMARY KEY          : id unik, diisi otomatis oleh SERIAL
--   NOT NULL             : kolom wajib tidak boleh kosong
--   UNIQUE               : judul tidak boleh kembar
--   CHECK (length >= 3)  : aturan "judul minimal 3 karakter" dari Tambah.jsx
--                          dipindah ke database agar tetap berlaku walau
--                          data masuk lewat psql, bukan hanya lewat form
--   CHECK (IN ...)       : kebutuhan_cahaya hanya boleh teduh/sedang/penuh,
--                          sama seperti <select> di Tambah.jsx
--   FOREIGN KEY          : kategori_id harus ada di tabel kategori
--   ON DELETE RESTRICT   : kategori yang masih punya item tidak bisa dihapus,
--                          supaya tanaman tidak hilang tanpa disadari
-- ---------------------------------------------------------------------
CREATE TABLE item (
  id               SERIAL PRIMARY KEY,
  judul            VARCHAR(100) NOT NULL UNIQUE
                     CHECK (length(trim(judul)) >= 3),
  kategori_id      INT          NOT NULL
                     REFERENCES kategori(id) ON DELETE RESTRICT,
  nama_latin       VARCHAR(100),
  frekuensi_siram  VARCHAR(30),
  kebutuhan_cahaya VARCHAR(10)  NOT NULL
                     CHECK (kebutuhan_cahaya IN ('teduh', 'sedang', 'penuh')),
  dibuat_pada      TIMESTAMPTZ  NOT NULL DEFAULT now()
);

-- Index pada foreign key: PostgreSQL tidak membuatnya otomatis, padahal
-- dipakai setiap kali JOIN item ke kategori atau saat cek ON DELETE RESTRICT.
CREATE INDEX idx_item_kategori ON item (kategori_id);

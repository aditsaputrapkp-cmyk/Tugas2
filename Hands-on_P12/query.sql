-- ============================================================
-- Hands-on Pertemuan 12: Basis Data PostgreSQL
-- NIM 124140078
--
-- Berkas ini menampung semua query yang dipakai selama hands-on.
-- Dijalankan dengan psql:
--   psql -U postgres -h 127.0.0.1 -p 5432 -d krs_124140078 -f query.sql
-- ============================================================


-- ------------------------------------------------------------
-- 1. Membuat basis data
--    Dijalankan dari database postgres, bukan dari krs_124140078.
-- ------------------------------------------------------------
-- CREATE DATABASE krs_124140078;


-- ------------------------------------------------------------
-- 2. Membuat tabel
--    Isi schema.sql, dijalankan di dalam krs_124140078.
-- ------------------------------------------------------------
CREATE TABLE mahasiswa (
  id SERIAL PRIMARY KEY,
  nim CHAR(9) UNIQUE NOT NULL,
  nama TEXT NOT NULL
);

CREATE TABLE matkul (
  id SERIAL PRIMARY KEY,
  kode VARCHAR(12) UNIQUE NOT NULL,
  nama TEXT NOT NULL,
  sks INT NOT NULL CHECK (sks BETWEEN 1 AND 6)
);

CREATE TABLE krs (
  mahasiswa_id INT REFERENCES mahasiswa(id) ON DELETE CASCADE,
  matkul_id INT REFERENCES matkul(id),
  semester INT NOT NULL,
  PRIMARY KEY (mahasiswa_id, matkul_id, semester)
);


-- ------------------------------------------------------------
-- 3. Mengisi data awal
--    Isi seed.sql, dijalankan di dalam krs_124140078.
-- ------------------------------------------------------------
INSERT INTO mahasiswa (nim, nama) VALUES
  ('124140101', 'Rani'), ('124140102', 'Bima'), ('124150103', 'Sari');

INSERT INTO matkul (kode, nama, sks) VALUES
  ('IF25-22014', 'Pengembangan Aplikasi Web', 3),
  ('IF25-22017', 'Pengembangan Aplikasi Mobile', 3),
  ('IF25-21012', 'Basis Data', 3),
  ('IF25-21020', 'Jaringan Komputer', 3),
  ('IF25-21099', 'Kerja Praktik', 2);

INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  (1, 1, 3), (1, 2, 3), (1, 3, 3), (2, 1, 3), (2, 4, 3), (3, 3, 3);


-- ------------------------------------------------------------
-- 4. Pemeriksaan awal setelah seed
-- ------------------------------------------------------------
SELECT * FROM mahasiswa ORDER BY id;
SELECT * FROM matkul ORDER BY id;
SELECT * FROM krs ORDER BY mahasiswa_id, matkul_id;


-- ------------------------------------------------------------
-- 5. Soal 1.1 Data diri
--    A = 8, jadi jumlah matkul = 3 + (A mod 3) = 3 + 2 = 5.
--    Nama dan NIM diisi sendiri, bukan data seed.
-- ------------------------------------------------------------
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140078', 'Adit Saputra')
RETURNING id, nim, nama;

-- id mahasiswa dan id matkul diambil lewat SELECT agar tidak perlu
-- menulis angka id secara manual dan tidak salah bila id berubah.
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, k.id, 3
FROM mahasiswa m
CROSS JOIN matkul k
WHERE m.nim = '124140078'
  AND k.kode IN (
    'IF25-22014', 'IF25-22017', 'IF25-21012',
    'IF25-21020', 'IF25-21099'
  );

-- Pemeriksaan hasil: harus 5 baris, semuanya semester 3.
SELECT m.nim, m.nama, k.kode, k.nama AS matkul, k.sks, kr.semester
FROM krs kr
JOIN mahasiswa m ON m.id = kr.mahasiswa_id
JOIN matkul k   ON k.id = kr.matkul_id
WHERE m.nim = '124140078'
ORDER BY k.kode;

-- Total SKS harus 14, lebih dari 6 + B = 13 (dipakai di Soal 2.2).
SELECT SUM(k.sks) AS total_sks
FROM krs kr
JOIN matkul k ON k.id = kr.matkul_id
WHERE kr.mahasiswa_id = (SELECT id FROM mahasiswa WHERE nim = '124140078');


-- ------------------------------------------------------------
-- 6. Soal 2.1 KRS lengkap semester 3 (JOIN tiga tabel)
--    krs jadi penghubung: mahasiswa_id -> mahasiswa.id,
--    matkul_id -> matkul.id.
-- ------------------------------------------------------------
SELECT m.nama AS mahasiswa, k.nama AS matkul, k.sks
FROM krs kr
JOIN mahasiswa m ON m.id = kr.mahasiswa_id
JOIN matkul k    ON k.id = kr.matkul_id
WHERE kr.semester = 3
ORDER BY m.nama, k.nama;

-- Jumlah matkul dan total SKS per mahasiswa pada semester 3.
SELECT m.nama AS mahasiswa, COUNT(*) AS jumlah_matkul, SUM(k.sks) AS total_sks
FROM krs kr
JOIN mahasiswa m ON m.id = kr.mahasiswa_id
JOIN matkul k    ON k.id = kr.matkul_id
WHERE kr.semester = 3
GROUP BY m.nama
ORDER BY m.nama;


-- ------------------------------------------------------------
-- 7. Soal 2.2 Rekap total SKS per mahasiswa
--    B = 7, jadi ambangnya 6 + B = 13.
--    HAVING dipakai karena menyaring hasil SUM, bukan baris biasa.
-- ------------------------------------------------------------
SELECT m.nim, m.nama AS mahasiswa, SUM(k.sks) AS total_sks
FROM krs kr
JOIN mahasiswa m ON m.id = kr.mahasiswa_id
JOIN matkul k    ON k.id = kr.matkul_id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(k.sks) > 13
ORDER BY total_sks DESC;

-- Pembanding: tanpa HAVING, semua mahasiswa tampil (14, 9, 6, 3).
SELECT m.nim, m.nama AS mahasiswa, SUM(k.sks) AS total_sks
FROM krs kr
JOIN mahasiswa m ON m.id = kr.mahasiswa_id
JOIN matkul k    ON k.id = kr.matkul_id
GROUP BY m.id, m.nim, m.nama
ORDER BY total_sks DESC;

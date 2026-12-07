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
-- 4. Pemeriksaan
-- ------------------------------------------------------------
SELECT * FROM mahasiswa ORDER BY id;
SELECT * FROM matkul ORDER BY id;
SELECT * FROM krs ORDER BY mahasiswa_id, matkul_id;

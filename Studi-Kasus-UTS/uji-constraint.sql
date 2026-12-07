-- =====================================================================
-- Uji constraint: setiap perintah di bawah ini HARUS gagal.
-- Dijalankan dengan ON_ERROR_STOP=0 agar psql melanjutkan ke perintah
-- berikutnya walaupun ada yang error.
-- =====================================================================

\echo '--- 1. judul kurang dari 3 karakter (harus ditolak CHECK) ---'
INSERT INTO item (judul, kategori_id, kebutuhan_cahaya)
VALUES ('ab', (SELECT id FROM kategori WHERE nama = 'Daun'), 'teduh');

\echo '--- 2. judul hanya spasi (harus ditolak CHECK) ---'
INSERT INTO item (judul, kategori_id, kebutuhan_cahaya)
VALUES ('   ', (SELECT id FROM kategori WHERE nama = 'Daun'), 'teduh');

\echo '--- 3. judul duplikat (harus ditolak UNIQUE) ---'
INSERT INTO item (judul, kategori_id, kebutuhan_cahaya)
VALUES ('Lidah Buaya', (SELECT id FROM kategori WHERE nama = 'Daun'), 'teduh');

\echo '--- 4. kebutuhan_cahaya di luar pilihan (harus ditolak CHECK) ---'
INSERT INTO item (judul, kategori_id, kebutuhan_cahaya)
VALUES ('Uji Cahaya', (SELECT id FROM kategori WHERE nama = 'Daun'), 'gelap');

\echo '--- 5. kategori_id tidak ada di tabel kategori (harus ditolak FOREIGN KEY) ---'
INSERT INTO item (judul, kategori_id, kebutuhan_cahaya)
VALUES ('Uji Kategori', 9999, 'teduh');

\echo '--- 6. kategori_id NULL (harus ditolak NOT NULL) ---'
INSERT INTO item (judul, kategori_id, kebutuhan_cahaya)
VALUES ('Uji Null', NULL, 'teduh');

\echo '--- 7. nama kategori duplikat (harus ditolak UNIQUE) ---'
INSERT INTO kategori (nama) VALUES ('Daun');

\echo '--- 8. hapus kategori yang masih punya item (harus ditolak RESTRICT) ---'
DELETE FROM kategori WHERE nama = 'Daun';

\echo '--- 9. INSERT yang benar (harus BERHASIL) ---'
INSERT INTO item (judul, kategori_id, kebutuhan_cahaya)
VALUES ('Uji Valid', (SELECT id FROM kategori WHERE nama = 'Bunga'), 'sedang');
DELETE FROM item WHERE judul = 'Uji Valid';

\echo '--- selesai: data kembali seperti semula ---'

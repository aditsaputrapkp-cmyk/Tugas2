-- =====================================================================
-- Latihan query pada tabel kategori dan item
-- Jalankan: psql -d uts_124140078 -f query.sql
-- =====================================================================

-- ---------------------------------------------------------------------
-- 1. JOIN dua tabel: daftar seluruh tanaman beserta nama kategorinya.
--    Kolom kategori_id tidak berguna dibaca langsung (angkanya saja),
--    jadi di-JOIN ke tabel kategori agar namanya muncul.
-- ---------------------------------------------------------------------
SELECT i.id,
       i.judul,
       k.nama AS kategori,
       i.nama_latin,
       i.frekuensi_siram,
       i.kebutuhan_cahaya
FROM item i
JOIN kategori k ON k.id = i.kategori_id
ORDER BY k.nama, i.judul;

-- ---------------------------------------------------------------------
-- 2. GROUP BY: jumlah tanaman per kategori.
--    Ini menggantikan hitungan manual di Statistik.jsx yang memakai
--    items.reduce(...). Database yang menghitung, bukan browser.
-- ---------------------------------------------------------------------
SELECT k.nama AS kategori,
       count(i.id) AS jumlah_tanaman
FROM kategori k
LEFT JOIN item i ON i.kategori_id = k.id
GROUP BY k.id, k.nama
ORDER BY jumlah_tanaman DESC, k.nama;

-- ---------------------------------------------------------------------
-- 3. HAVING: hanya kategori yang punya lebih dari 2 tanaman.
--    WHERE menyaring baris sebelum dikelompokkan, HAVING menyaring
--    hasil kelompok setelah count() dihitung.
-- ---------------------------------------------------------------------
SELECT k.nama AS kategori,
       count(i.id) AS jumlah_tanaman
FROM kategori k
JOIN item i ON i.kategori_id = k.id
GROUP BY k.id, k.nama
HAVING count(i.id) > 2
ORDER BY jumlah_tanaman DESC;

-- ---------------------------------------------------------------------
-- 4. Filter + urut: tanaman yang butuh cahaya penuh, urut judul.
-- ---------------------------------------------------------------------
SELECT i.judul, k.nama AS kategori, i.kebutuhan_cahaya
FROM item i
JOIN kategori k ON k.id = i.kategori_id
WHERE i.kebutuhan_cahaya = 'penuh'
ORDER BY i.judul;

-- ---------------------------------------------------------------------
-- 5. Pencarian: judul atau nama latin mengandung kata tertentu.
--    ILIKE = LIKE yang tidak membedakan huruf besar/kecil.
-- ---------------------------------------------------------------------
SELECT i.judul, i.nama_latin
FROM item i
WHERE i.judul ILIKE '%a%' OR i.nama_latin ILIKE '%a%'
ORDER BY i.judul;

-- ---------------------------------------------------------------------
-- 6. Kategori yang belum punya tanaman sama sekali.
--    LEFT JOIN + IS NULL adalah cara standar mencari baris yatim.
-- ---------------------------------------------------------------------
SELECT k.nama AS kategori
FROM kategori k
LEFT JOIN item i ON i.kategori_id = k.id
WHERE i.id IS NULL;

-- ---------------------------------------------------------------------
-- 7. UPDATE dengan WHERE: ubah frekuensi siram satu tanaman saja.
--    Tanpa WHERE, seluruh 10 baris akan ikut berubah.
-- ---------------------------------------------------------------------
SELECT judul, frekuensi_siram FROM item WHERE judul = 'Kaktus Mini';

UPDATE item
SET frekuensi_siram = '1x tiga minggu'
WHERE judul = 'Kaktus Mini';

SELECT judul, frekuensi_siram FROM item WHERE judul = 'Kaktus Mini';

-- dikembalikan seperti semula
UPDATE item
SET frekuensi_siram = '1x dua minggu'
WHERE judul = 'Kaktus Mini';

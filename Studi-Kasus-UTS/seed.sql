-- =====================================================================
-- Data awal: 4 kategori + 10 tanaman
-- Diambil dari app/public/data/koleksi.json di repo uts-paw, supaya isi
-- website UTS tetap sama persis setelah pindah ke PostgreSQL.
-- =====================================================================

INSERT INTO kategori (nama, deskripsi) VALUES
  ('Daun',    'Tanaman hias yang keindahannya terletak pada bentuk dan corak daun.'),
  ('Bunga',   'Tanaman hias yang dipelihara untuk menikmati bunganya.'),
  ('Sukulen', 'Tanaman berdaging yang menyimpan air, tahan terhadap kekeringan.'),
  ('Gantung', 'Tanaman yang ditanam di pot gantung dan tumbuh menjuntai.');

-- kategori_id diambil lewat subquery nama, bukan angka 1..4, supaya tidak
-- bergantung pada urutan SERIAL.
INSERT INTO item (judul, kategori_id, nama_latin, frekuensi_siram, kebutuhan_cahaya) VALUES
  ('Lidah Buaya',      (SELECT id FROM kategori WHERE nama = 'Daun'),
   'Sansevieria trifasciata',    '1x seminggu',    'teduh'),
  ('Anggrek Bulan',    (SELECT id FROM kategori WHERE nama = 'Bunga'),
   'Phalaenopsis amabilis',      '2x seminggu',    'sedang'),
  ('Kaktus Mini',      (SELECT id FROM kategori WHERE nama = 'Sukulen'),
   'Mammillaria elongata',       '1x dua minggu',  'penuh'),
  ('Mawar Batu',       (SELECT id FROM kategori WHERE nama = 'Sukulen'),
   'Echeveria elagans',          '1x seminggu',    'penuh'),
  ('Sri Rejeki',       (SELECT id FROM kategori WHERE nama = 'Daun'),
   'Aglaonema commutatum',       '2x seminggu',    'teduh'),
  ('Janda Bolong',     (SELECT id FROM kategori WHERE nama = 'Daun'),
   'Monstera adansonii',         '2x seminggu',    'teduh'),
  ('Pakis Boston',     (SELECT id FROM kategori WHERE nama = 'Gantung'),
   'Nephrolepis exaltatas',      '3x seminggu',    'teduh'),
  ('Kuping Gajah',     (SELECT id FROM kategori WHERE nama = 'Daun'),
   'Anthurium crystallinum',     '3x seminggu',    'sedang'),
  ('Kembang Sepatu',   (SELECT id FROM kategori WHERE nama = 'Bunga'),
   'Hibiscus rosa-sinensis',     '3x seminggu',    'teduh'),
  ('Untaian Mutiara',  (SELECT id FROM kategori WHERE nama = 'Gantung'),
   'Senecio rowleyanus',         '1x seminggu',    'penuh');

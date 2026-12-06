# Draft Jawaban Soal 4 (P11 Tingkat 3)

> Salin isi bagian "Jawaban" ke lembar hands-on P11. Berkas bukti ada di
> `Hands-on_P11/screenshots/` dan `Hands-on_P11/bukti-console/`.

Nama: ____________________  NIM: ____________________
Nilai A = ____  Nilai B = ____

---

## Jawaban

**Soal 4. Jalankan halaman KRS P7 dan catat pesan di Console sebelum dan sesudah
CORS dipasang.**

### Sebelum CORS

Halaman beranda P7 (`http://localhost:3000`) menampilkan
`Gagal memuat mata kuliah: Failed to fetch`. Di tab Console muncul:

```
Access to fetch at 'http://localhost:8000/matkul' from origin 'http://localhost:3000'
has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present
on the requested resource.
GET http://localhost:8000/matkul net::ERR_FAILED
Failed to load resource: net::ERR_FAILED
```

Bukti: `screenshots/04-sebelum-cors.png`, teks lengkap di
`bukti-console/console-sebelum-cors.json`.

### Sesudah CORS

Setelah `CORSMiddleware` dengan `allow_origins=["http://localhost:3000"]` dipasang,
pesan CORS di atas hilang dan Console hanya menyisakan pesan informatif React
DevTools; permintaan tercatat `HTTP 200 http://localhost:8000/matkul`. Halaman
menampilkan empat kartu mata kuliah.

Bukti: `screenshots/05-sesudah-cors.png`, `screenshots/06-krs-tabel.png`,
`screenshots/07-form-galat.png`, teks lengkap di
`bukti-console/console-sesudah-cors.json`.

### Satu kalimat alasan

Sebelum CORS, browser menolak membaca balasan `GET /matkul` karena header
`Access-Control-Allow-Origin` tidak ada, sehingga `fetch` gagal di level jaringan
(`net::ERR_FAILED`) dan `catch` hanya menerima `TypeError: Failed to fetch`; setelah
`CORSMiddleware` mengizinkan `http://localhost:3000`, header itu ada, respons 200
terbaca, dan kartu mata kuliah tampil.

### Catatan pengamatan

- Galat `404 /favicon.ico` muncul di kedua kondisi dan bukan berasal dari API, jadi
  tidak boleh disimpulkan sebagai penyebab kegagalan.
- Pesan `Failed to fetch` dari browser tidak menyebut penyebabnya. Karena itu di
  `lib/matkul.js` galat tersebut diterjemahkan menjadi pesan yang menyebut server
  mati atau CORS belum diizinkan, dan halaman juga menampilkan `Sumber data:
  http://localhost:8000/matkul` supaya alamat yang gagal langsung terlihat.

---

## Cara Mengulang Percobaan

Lihat `bukti-console/README.md`. Ringkasnya: jalankan Next.js P7 di port 3000,
jalankan `main_tanpa_cors.py` di port 8000 lalu `node tangkap.js sebelum
..\screenshots`, ganti dengan `main_dengan_cors.py` lalu `node tangkap.js sesudah
..\screenshots`.

Catatan kejujuran: `GET /matkul` (TODO 1) belum dikerjakan, sehingga kedua berkas
`main_*.py` di folder ini adalah salinan `starter/main.py` yang ditambah endpoint
`GET /matkul` agar kegagalan yang teramati benar-benar karena CORS, bukan karena 404.

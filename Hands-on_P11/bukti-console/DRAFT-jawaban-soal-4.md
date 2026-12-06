# Draft Jawaban Soal 4 (P11 Tingkat 3)

Nama: ____________________  NIM: ____________________
Nilai A = ____  Nilai B = ____

---

## Jawaban

**Soal 4. Jalankan halaman KRS P7 dan catat pesan di Console sebelum dan sesudah
CORS dipasang.**

Saya jalankan Next.js P7 di port 3000 dan FastAPI di port 8000, lalu buka beranda
KRS sambil melihat tab Console. Percobaan diulang dua kali: tanpa `CORSMiddleware`,
lalu dengan `allow_origins=["http://localhost:3000"]`.

**Sebelum CORS.** Halaman menulis `Gagal memuat mata kuliah: Failed to fetch`.
Console:

```
Access to fetch at 'http://localhost:8000/matkul' from origin 'http://localhost:3000'
has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present
on the requested resource.
GET http://localhost:8000/matkul net::ERR_FAILED
Failed to load resource: net::ERR_FAILED
```

**Sesudah CORS.** Ketiga pesan itu hilang, permintaan tercatat `HTTP 200`, dan empat
kartu mata kuliah tampil. Console hanya menyisakan info React DevTools dan galat
`/favicon.ico` yang muncul di kedua kondisi.

**Alasan.** Tanpa header `Access-Control-Allow-Origin`, browser membatalkan balasan
`GET /matkul` di level jaringan sehingga `fetch` hanya melempar `TypeError: Failed to
fetch`; setelah CORS diizinkan, header itu ada, balasan 200 terbaca, dan data tampil.

Bukti: `screenshots/04`–`07`, `bukti-console/console-*.json`.

Catatan: `GET /matkul` (TODO 1) belum dikerjakan, jadi `main_*.py` di folder bukti
adalah salinan `starter/main.py` yang saya tambahi endpoint itu agar yang diuji
benar-benar CORS, bukan 404.

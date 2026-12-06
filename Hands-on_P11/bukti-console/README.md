# Bukti Soal 4 — Pesan Console halaman KRS P7 sebelum dan sesudah CORS

Soal 4 (P11 Tingkat 3): jalankan halaman KRS P7, catat pesan di Console sebelum dan
sesudah `CORSMiddleware` dipasang.

Tangkapan layar ada di `Hands-on_P11/screenshots/`:

| Berkas | Isi |
|---|---|
| `04-sebelum-cors.png` | Beranda P7, API tanpa CORS: `Gagal memuat mata kuliah: Failed to fetch` |
| `05-sesudah-cors.png` | Beranda P7, API ber-CORS: empat kartu mata kuliah tampil |
| `06-krs-tabel.png` | Halaman KRS: tabel pilihan + total 6 dari 27 SKS |
| `07-form-galat.png` | Formulir KRS dengan tiga pesan galat di dekat kolomnya |

Teks Console-nya ada di `console-sebelum-cors.json` dan `console-sesudah-cors.json`.

## Cara merekam

`tangkap.js` membuat tangkapan layar, `rekam-console.js` mencatat Console. Keduanya
memakai Chrome yang sudah terpasang lewat Playwright, jadi yang tercatat sama dengan
yang tampil di tab Console DevTools.

```powershell
# 0. sekali saja: playwright-core (tanpa mengunduh browser)
npm install playwright-core

# 1. terminal A: Next.js P7
cd Hands-on_P7/starter; npm run dev

# 2. terminal B: API tanpa CORS, rekam keadaan gagal
cd Hands-on_P11/bukti-console
..\starter\.venv\Scripts\python.exe -m uvicorn main_tanpa_cors:app --port 8000
node tangkap.js sebelum ..\screenshots
node rekam-console.js sebelum-cors

# 3. terminal B: ganti dengan API ber-CORS, rekam keadaan berhasil
..\starter\.venv\Scripts\python.exe -m uvicorn main_dengan_cors:app --port 8000
node tangkap.js sesudah ..\screenshots
node rekam-console.js sesudah-cors
```

`main_tanpa_cors.py` dan `main_dengan_cors.py` adalah salinan `Hands-on_P11/starter/main.py`
(blok `CORSMiddleware`-nya identik dengan commit `4b7fc7e`) ditambah `GET /matkul`,
karena TODO 1 P11 belum dikerjakan sehingga endpoint itu belum ada di repo. Tanpa
`GET /matkul`, percobaan "sebelum CORS" akan berhenti di 404, bukan di CORS.

## Sebelum CORS — `console-sebelum-cors.json`

```
[console.info]  %cDownload the React DevTools for a better development experience: ...
[console.error] Failed to load resource: the server responded with a status of 404 (Not Found)   ← /favicon.ico, bukan API
[console.error] Access to fetch at 'http://localhost:8000/matkul' from origin 'http://localhost:3000'
                has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is
                present on the requested resource.
[requestfailed] GET http://localhost:8000/matkul -> net::ERR_FAILED
[console.error] Failed to load resource: net::ERR_FAILED                                          ← /matkul
```

Halaman: `Gagal memuat mata kuliah: Failed to fetch` + `Sumber data: http://localhost:8000/matkul`.

## Sesudah CORS — `console-sesudah-cors.json`

```
[console.info]  %cDownload the React DevTools for a better development experience: ...
[console.error] Failed to load resource: the server responded with a status of 404 (Not Found)   ← /favicon.ico saja
[response]      HTTP 200 http://localhost:8000/matkul
```

Halaman: 4 kartu mata kuliah tampil (Pengembangan Aplikasi Web, Pengembangan
Aplikasi Mobile, Basis Data, Kerja Praktik).

## Satu kalimat alasan

Sebelum CORS, browser menolak membaca balasan `GET /matkul` karena tidak ada header
`Access-Control-Allow-Origin`, sehingga `fetch` gagal di level jaringan
(`net::ERR_FAILED`) dan `catch` hanya menerima `TypeError: Failed to fetch`; setelah
`CORSMiddleware` mengizinkan `http://localhost:3000`, header itu ada, respons 200
terbaca, dan kartu tampil.

## Catatan

- `Failed to load resource: 404` untuk `/favicon.ico` muncul di kedua kondisi dan
  tidak berhubungan dengan API — jangan dikira itu penyebab galat.
- Pesan `Failed to fetch` sengaja diterjemahkan di `lib/matkul.js` menjadi pesan yang
  menyebut server mati / CORS belum diizinkan, karena pesan asli browser tidak
  memberi tahu penyebabnya.
- `07-form-galat.png` memakai galat validasi sisi klien P7 (pola kode, nama minimal
  3 huruf, SKS 1–6). Pesan 422 dari FastAPI (`detail[0].msg`) baru muncul setelah
  formulir mengirim POST, yaitu TODO Soal 3.2 P11.

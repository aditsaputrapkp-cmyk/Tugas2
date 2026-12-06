# Draft Jawaban Soal 4 (P11 Tingkat 3)

> Salin bagian "Jawaban" ke lembar hands-on P11. Bukti ada di
> `Hands-on_P11/screenshots/` dan `Hands-on_P11/bukti-console/`.

Nama: ____________________  NIM: ____________________
Nilai A = ____  Nilai B = ____

---

## Jawaban

**Soal 4. Jalankan halaman KRS P7 dan catat pesan di Console sebelum dan sesudah
CORS dipasang.**

### Yang saya lakukan

Saya menyalakan dua hal sekaligus: halaman Next.js P7 di `http://localhost:3000`
dan server FastAPI di `http://localhost:8000`. Lalu saya buka halaman beranda KRS
dan mengamati tab Console di DevTools. Percobaan saya ulang dua kali dengan
satu-satunya perbedaan: pada percobaan pertama `CORSMiddleware` sengaja tidak
dipasang, pada percobaan kedua dipasang dengan
`allow_origins=["http://localhost:3000"]`.

### Sebelum CORS

Halaman gagal menampilkan daftar mata kuliah dan hanya menulis
`Gagal memuat mata kuliah: Failed to fetch`. Di Console ada tiga baris yang saling
berkaitan: peringatan bahwa permintaan ke `http://localhost:8000/matkul` diblokir
karena balasannya tidak membawa header `Access-Control-Allow-Origin`, lalu
`net::ERR_FAILED`, lalu `Failed to load resource: net::ERR_FAILED`. Artinya
permintaan itu tidak pernah sampai ke kode JavaScript saya — browser sendiri yang
membatalkannya di tengah jalan. Saya juga melihat satu galat `404 (Not Found)` yang
ternyata berasal dari `/favicon.ico`, bukan dari API, jadi saya tidak menghitungnya
sebagai penyebab kegagalan.

Bukti: `screenshots/04-sebelum-cors.png`, teks lengkap di
`bukti-console/console-sebelum-cors.json`.

### Sesudah CORS

Ketiga pesan CORS tadi hilang total. Permintaan ke `/matkul` tercatat berhasil
dengan status 200, dan halaman menampilkan empat kartu mata kuliah beserta tombol
"Ambil mata kuliah". Di Console hanya tersisa pesan informatif React DevTools dan
galat favicon yang sama seperti sebelumnya — tidak ada lagi galat yang berkaitan
dengan pengambilan data.

Bukti: `screenshots/05-sesudah-cors.png`, `screenshots/06-krs-tabel.png`,
`screenshots/07-form-galat.png`, teks lengkap di
`bukti-console/console-sesudah-cors.json`.

### Alasan satu kalimat

Sebelum CORS dipasang, browser menolak membuka balasan `GET /matkul` karena tidak
ada header `Access-Control-Allow-Origin`, sehingga `fetch` gagal di tingkat jaringan
dan yang tertangkap di blok `catch` cuma `TypeError: Failed to fetch`; setelah
`CORSMiddleware` mengizinkan `http://localhost:3000`, header itu ikut dikirim,
balasan 200 bisa dibaca, dan kartu mata kuliah pun muncul.

### Hal yang saya pelajari dari percobaan ini

Pesan `Failed to fetch` sama sekali tidak memberi petunjuk penyebabnya — bisa server
mati, bisa CORS ditolak. Karena itu saya mengubah penanganan galat di
`lib/matkul.js` agar menerjemahkannya menjadi pesan yang menyebut kedua kemungkinan
tersebut, dan halaman saya buat ikut menampilkan
`Sumber data: http://localhost:8000/matkul` supaya alamat yang bermasalah langsung
kelihatan saat presentasi.

### Catatan jujur

Endpoint `GET /matkul` (TODO 1) belum saya kerjakan, jadi kedua berkas `main_*.py`
di folder bukti adalah salinan `starter/main.py` yang saya tambahi endpoint
tersebut. Tanpa itu, percobaan "sebelum CORS" akan berhenti di 404 dan bukan menguji
CORS sama sekali.

---

## Cara Mengulang Percobaan

Lihat `bukti-console/README.md`. Ringkasnya: jalankan Next.js P7 di port 3000,
jalankan `main_tanpa_cors.py` di port 8000 lalu
`node tangkap.js sebelum ..\screenshots`, ganti dengan `main_dengan_cors.py` lalu
`node tangkap.js sesudah ..\screenshots`.

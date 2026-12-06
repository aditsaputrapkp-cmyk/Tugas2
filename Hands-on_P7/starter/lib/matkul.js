// Alamat dasar API FastAPI (hands-on P11).
//
// Sejak P11, halaman KRS tidak lagi membaca public/matkul.json, melainkan
// mengambil data dari server FastAPI. Alamat bisa diubah lewat
// NEXT_PUBLIC_API_URL di .env.local.
export const BASE_API = (
  process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000"
).replace(/\/+$/, "");

/**
 * Mengambil daftar mata kuliah dari GET {BASE_API}/matkul.
 *
 * `fetch` hanya melempar error saat jaringan gagal (server mati atau CORS
 * ditolak). Balasan 404/422/500 tetap dianggap berhasil diterima, sehingga
 * status dan bentuk balasan harus diperiksa sendiri. Tanpa pemeriksaan ini,
 * balasan galat FastAPI seperti {"detail": "Not Found"} akan masuk ke state
 * dan merusak render.
 */
export async function ambilMatkul() {
  const url = `${BASE_API}/matkul`;

  let res;
  try {
    res = await fetch(url, { cache: "no-store" });
  } catch {
    // Penyebab paling sering: server FastAPI belum dijalankan, atau
    // CORSMiddleware belum mengizinkan http://localhost:3000.
    throw new Error(
      `Tidak bisa menghubungi ${url}. Pastikan server FastAPI berjalan dan CORS mengizinkan http://localhost:3000.`,
    );
  }

  if (res.status === 404) {
    throw new Error(
      `Endpoint ${url} belum tersedia (HTTP 404). Kerjakan TODO 1 pada P11: GET /matkul.`,
    );
  }

  if (!res.ok) {
    throw new Error(`Server membalas HTTP ${res.status} untuk ${url}.`);
  }

  let data;
  try {
    data = await res.json();
  } catch {
    throw new Error(`Balasan ${url} bukan JSON yang sah.`);
  }

  if (!Array.isArray(data)) {
    throw new Error(`Balasan ${url} bukan array, melainkan ${typeof data}.`);
  }

  return data;
}

/**
 * Mengirim mata kuliah baru ke POST {BASE_API}/matkul.
 *
 * Hasilnya selalu berupa objek { status, data, fieldErrors }, bukan lemparan
 * error, supaya pemanggil bisa menampilkan pesan per kolom formulir:
 * - 201: berhasil, `data` berisi matkul yang tersimpan (termasuk id).
 * - 409: kode sudah dipakai, pesannya masuk ke `fieldErrors.kode`.
 * - 422: validasi FastAPI, tiap `detail[i].loc` dipetakan ke nama kolom.
 *
 * Hanya kegagalan jaringan yang dilempar sebagai error.
 */
export async function kirimMatkul(payload) {
  const url = `${BASE_API}/matkul`;

  let res;
  try {
    res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
  } catch {
    throw new Error(
      `Tidak bisa menghubungi ${url}. Pastikan server FastAPI berjalan dan CORS mengizinkan http://localhost:3000.`,
    );
  }

  let data = null;
  try {
    data = await res.json();
  } catch {
    // 204 atau balasan kosong tidak punya body JSON.
  }

  const fieldErrors = {};
  let pesan = null;

  if (res.status === 422 && data && Array.isArray(data.detail)) {
    // detail[i].loc berbentuk ["body", "sks"]; ambil nama kolom terakhir.
    for (const d of data.detail) {
      const kolom = Array.isArray(d.loc) ? d.loc[d.loc.length - 1] : null;
      if (kolom) fieldErrors[kolom] = d.msg;
    }
    pesan = "Data ditolak server. Periksa kembali isian.";
  } else if (res.status === 409) {
    fieldErrors.kode = data?.detail ?? "Kode sudah dipakai.";
    pesan = "Kode mata kuliah sudah ada di server.";
  } else if (!res.ok) {
    pesan = `Server membalas HTTP ${res.status}.`;
  }

  return { status: res.status, data, fieldErrors, pesan };
}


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

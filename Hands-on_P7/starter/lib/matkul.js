export async function ambilMatkul() {
  const res = await fetch("/matkul.json", { cache: "no-store" });
  if (!res.ok) {
    throw new Error(`Gagal mengambil data (HTTP ${res.status})`);
  }
  return res.json();
}

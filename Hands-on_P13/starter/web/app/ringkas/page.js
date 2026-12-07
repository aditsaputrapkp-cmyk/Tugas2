"use client";

import { useRef, useState } from "react";

const API = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [hasil, setHasil] = useState(null);
  const [galat, setGalat] = useState("");
  const [pesan, setPesan] = useState("");
  const kendali = useRef(null);

  async function ringkas() {
    kendali.current = new AbortController();
    setMemuat(true);
    setGalat("");
    setHasil(null);
    setPesan("Memproses... perkiraan 5-15 detik.");

    try {
      const r = await fetch(`${API}/ringkas`, {
        method: "POST",
        signal: kendali.current.signal,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
      });

      if (r.status === 502) {
        throw new Error("Model sedang tidak tersedia. Silakan coba lagi.");
      }
      if (!r.ok) {
        throw new Error(`Permintaan gagal (${r.status}).`);
      }

      setHasil(await r.json());
      setPesan("");
    } catch (e) {
      if (e.name === "AbortError") {
        setPesan("Dibatalkan.");
      } else {
        setPesan("");
        setGalat(
          e.name === "TypeError"
            ? "Tidak dapat menghubungi server. Pastikan API sudah berjalan, lalu coba lagi."
            : e.message || "Terjadi kesalahan. Silakan coba lagi."
        );
      }
    } finally {
      setMemuat(false);
    }
  }

  function batalkan() {
    kendali.current?.abort();
  }

  function ubahPoin(index, nilai) {
    setHasil((lama) => {
      if (!lama) return lama;
      const poin = lama.poin.map((p, i) => (i === index ? nilai : p));
      return { ...lama, poin };
    });
  }

  return (
    <main style={styles.halaman}>
      <h1 style={styles.judul}>Saran Perawatan Tanaman</h1>

      <label htmlFor="teks" style={styles.label}>
        Deskripsi tanaman
      </label>
      <textarea
        id="teks"
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        rows={6}
        placeholder="Tulis deskripsi tanaman di sini."
        style={styles.textarea}
      />

      <div style={styles.tombol}>
        <button type="button" onClick={ringkas} disabled={memuat}>
          {memuat ? "Memproses..." : "Ringkas"}
        </button>
        {memuat && (
          <button type="button" onClick={batalkan}>
            Batalkan
          </button>
        )}
      </div>

      {pesan && <p style={styles.pesan}>{pesan}</p>}
      {galat && <p style={styles.galat}>{galat}</p>}

      {hasil && (
        <section style={styles.hasil}>
          <h2 style={styles.labelAi}>Dibuat AI</h2>
          {hasil.poin.map((poin, index) => (
            <textarea
              key={index}
              value={poin}
              onChange={(e) => ubahPoin(index, e.target.value)}
              rows={2}
              style={styles.textareaHasil}
            />
          ))}
          <p style={styles.kategori}>Kategori: {hasil.kategori}</p>
        </section>
      )}
    </main>
  );
}

const styles = {
  halaman: {
    maxWidth: 720,
    margin: "48px auto",
    padding: "0 20px",
    color: "#1f2933",
    fontFamily: 'ui-sans-serif, system-ui, "Segoe UI", sans-serif',
  },
  judul: {
    margin: "0 0 20px",
    fontSize: 26,
  },
  label: {
    display: "block",
    marginBottom: 8,
    fontWeight: 600,
  },
  textarea: {
    width: "100%",
    boxSizing: "border-box",
    padding: 10,
    border: "1px solid #b8b8b0",
    borderRadius: 6,
    font: "inherit",
    lineHeight: 1.6,
    resize: "vertical",
  },
  tombol: {
    display: "flex",
    gap: 10,
    marginTop: 12,
  },
  pesan: {
    marginTop: 14,
    color: "#475467",
  },
  galat: {
    marginTop: 14,
    padding: "10px 12px",
    border: "1px solid #f2b8b5",
    borderRadius: 6,
    background: "#fff4f3",
    color: "#8a1c13",
  },
  hasil: {
    marginTop: 24,
    paddingTop: 16,
    borderTop: "1px solid #e4e4de",
  },
  labelAi: {
    margin: "0 0 12px",
    fontSize: 16,
  },
  textareaHasil: {
    width: "100%",
    boxSizing: "border-box",
    marginBottom: 8,
    padding: 10,
    border: "1px solid #cbd2d9",
    borderRadius: 6,
    font: "inherit",
    lineHeight: 1.6,
    resize: "vertical",
  },
  kategori: {
    margin: "8px 0 0",
    color: "#52606d",
    fontSize: 14,
  },
};

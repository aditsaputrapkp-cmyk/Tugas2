"use client";

import { useState } from "react";
import Link from "next/link";
import { useKrs } from "../../context/KrsContext";
import { kirimMatkul } from "../../lib/matkul";

const POLA_KODE = /^IF\d{2}-\d{5}$/;

const AWAL = { kode: "", nama: "", sks: "3" };

export default function HalamanKrs() {
  const { pilihan, totalSks, batasSks, hapus, tambah, kosongkan } = useKrs();

  const [form, setForm] = useState(AWAL);
  const [galat, setGalat] = useState({});
  const [pesan, setPesan] = useState(null);
  const [sedangKirim, setSedangKirim] = useState(false);

  function ubah(e) {
    const { name, value } = e.target;
    setForm((lama) => ({ ...lama, [name]: value }));
    setGalat((lama) => ({ ...lama, [name]: undefined }));
    setPesan(null);
  }

  function validasi(nilai) {
    const hasil = {};

    if (!nilai.kode.trim()) {
      hasil.kode = "Kode wajib diisi.";
    } else if (!POLA_KODE.test(nilai.kode.trim())) {
      hasil.kode = "Format kode harus IF00-00000 (contoh IF25-22014).";
    }

    if (!nilai.nama.trim()) {
      hasil.nama = "Nama wajib diisi.";
    } else if (nilai.nama.trim().length < 3) {
      hasil.nama = "Nama minimal 3 huruf.";
    }

    const sks = Number(nilai.sks);
    if (!nilai.sks.trim()) {
      hasil.sks = "SKS wajib diisi.";
    } else if (!Number.isInteger(sks) || sks < 1 || sks > 6) {
      hasil.sks = "SKS harus bilangan bulat 1 sampai 6.";
    }

    if (!hasil.kode && pilihan.some((m) => m.kode === nilai.kode.trim())) {
      hasil.kode = "Kode ini sudah ada di KRS.";
    }

    if (Object.keys(hasil).length === 0 && totalSks + sks > batasSks) {
      hasil.sks = `Melebihi batas ${batasSks} SKS (total sekarang ${totalSks}).`;
    }

    return hasil;
  }

  async function kirim(e) {
    e.preventDefault();

    const nilai = {
      kode: form.kode.trim(),
      nama: form.nama.trim(),
      sks: form.sks.trim(),
    };

    // Tahap 1: validasi di sisi klien, sama seperti sebelumnya.
    const hasil = validasi(nilai);
    setGalat(hasil);

    if (Object.keys(hasil).length > 0) {
      setPesan(null);
      return;
    }

    // Tahap 2: kirim ke FastAPI. Server tetap memvalidasi ulang, dan pesan
    // 422/409 dari server ditampilkan di kolom yang bersangkutan.
    setSedangKirim(true);
    setPesan(null);
    try {
      const hasilKirim = await kirimMatkul({
        kode: nilai.kode,
        nama: nilai.nama,
        sks: Number(nilai.sks),
      });

      if (hasilKirim.status === 201) {
        tambah({
          kode: hasilKirim.data.kode,
          nama: hasilKirim.data.nama,
          sks: Number(hasilKirim.data.sks),
        });
        setForm(AWAL);
        setPesan(`Mata kuliah ${hasilKirim.data.nama} berhasil ditambahkan.`);
      } else {
        setGalat(hasilKirim.fieldErrors);
        setPesan(hasilKirim.pesan);
      }
    } catch (err) {
      setPesan(err.message);
    } finally {
      setSedangKirim(false);
    }
  }

  return (
    <main>
      <h1>KRS</h1>

      <p>
        Total SKS: <strong>{totalSks}</strong> dari batas {batasSks} SKS.
      </p>

      {pilihan.length === 0 ? (
        <p>Belum ada mata kuliah yang diambil.</p>
      ) : (
        <table className="tabel">
          <thead>
            <tr>
              <th>Kode</th>
              <th>Nama</th>
              <th>SKS</th>
              <th>Aksi</th>
            </tr>
          </thead>
          <tbody>
            {pilihan.map((m) => (
              <tr key={m.kode}>
                <td>{m.kode}</td>
                <td>
                  <Link href={`/matkul/${encodeURIComponent(m.kode)}`}>{m.nama}</Link>
                </td>
                <td>{m.sks}</td>
                <td>
                  <button type="button" onClick={() => hapus(m.kode)}>
                    Hapus
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}

      {pilihan.length > 0 && (
        <p>
          <button type="button" onClick={kosongkan}>
            Kosongkan KRS
          </button>
        </p>
      )}

      <h2>Tambah mata kuliah</h2>

      <form className="form" onSubmit={kirim} noValidate>
        <div>
          <label htmlFor="kode">Kode</label>
          <input
            id="kode"
            name="kode"
            value={form.kode}
            onChange={ubah}
            placeholder="IF25-22014"
            aria-invalid={Boolean(galat.kode)}
            aria-describedby={galat.kode ? "galat-kode" : undefined}
          />
          {galat.kode && (
            <span className="galat" id="galat-kode">
              {galat.kode}
            </span>
          )}
        </div>

        <div>
          <label htmlFor="nama">Nama</label>
          <input
            id="nama"
            name="nama"
            value={form.nama}
            onChange={ubah}
            placeholder="Pengembangan Aplikasi Web"
            aria-invalid={Boolean(galat.nama)}
            aria-describedby={galat.nama ? "galat-nama" : undefined}
          />
          {galat.nama && (
            <span className="galat" id="galat-nama">
              {galat.nama}
            </span>
          )}
        </div>

        <div>
          <label htmlFor="sks">SKS</label>
          <input
            id="sks"
            name="sks"
            type="number"
            min="1"
            max="6"
            value={form.sks}
            onChange={ubah}
            aria-invalid={Boolean(galat.sks)}
            aria-describedby={galat.sks ? "galat-sks" : undefined}
          />
          {galat.sks && (
            <span className="galat" id="galat-sks">
              {galat.sks}
            </span>
          )}
        </div>

        <div>
          <button type="submit" disabled={sedangKirim}>
            {sedangKirim ? "Menyimpan..." : "Tambah"}
          </button>
        </div>

        {pesan && (
          <p role={pesan.startsWith("Mata kuliah") ? "status" : "alert"}>{pesan}</p>
        )}
      </form>
    </main>
  );
}

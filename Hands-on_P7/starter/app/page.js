"use client";

import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";
import { useKrs } from "../context/KrsContext";
import { BASE_API } from "../lib/matkul";

// Soal 1.2: jumlah kartu = 3 + (A mod 3), A = 8 -> 3 + 2 = 5 kartu.
const JUMLAH_KARTU = 3 + (8 % 3);

// Alamat yang dipanggil halaman KRS. Inilah "alamat yang belum ada" pada
// masalah pembuka P11: sebelum server FastAPI menyediakan /matkul, alamat ini
// membalas 404 (atau gagal total bila server mati / CORS belum dipasang).
const URL_MATKUL = `${BASE_API}/matkul`;

export default function Beranda() {
  const { tambah, sudahDiambil, totalSks, batasSks, penuh } = useKrs();

  const [data, setData] = useState(null);
  const [memuat, setMemuat] = useState(true);
  const [galat, setGalat] = useState(null);

  useEffect(() => {
    let batal = false;

    fetch(URL_MATKUL)
      .then((r) => {
        // fetch tidak melempar error untuk 404/422/500, jadi status diperiksa
        // sendiri agar balasan galat FastAPI tidak masuk ke state.
        if (!r.ok) {
          throw new Error(`Server membalas HTTP ${r.status}`);
        }
        return r.json();
      })
      .then((hasil) => {
        if (batal) return;
        if (!Array.isArray(hasil)) {
          throw new Error("Balasan server bukan array");
        }
        setData(hasil);
      })
      .catch((e) => {
        if (batal) return;
        setGalat(e.message);
      })
      .finally(() => {
        if (!batal) setMemuat(false);
      });

    return () => {
      batal = true;
    };
  }, []);

  return (
    <main>
      <h1>Mata kuliah</h1>

      <p>
        Total SKS diambil: <strong>{totalSks}</strong> dari batas {batasSks} SKS.
      </p>

      {penuh && (
        <p role="alert">
          Batas SKS tercapai. Total sudah {totalSks} dari {batasSks} SKS.
        </p>
      )}

      {memuat && <p>Memuat mata kuliah...</p>}

      {galat && (
        <div role="alert">
          <p>Gagal memuat mata kuliah: {galat}</p>
          <p>
            Sumber data: <code>{URL_MATKUL}</code>
          </p>
        </div>
      )}

      {!memuat &&
        !galat &&
        data &&
        data.slice(0, JUMLAH_KARTU).map((m) => {
          const sudah = sudahDiambil(m.kode);
          const lewatBatas = totalSks + Number(m.sks) > batasSks;
          return (
            <KartuMatkul
              key={m.kode}
              kode={m.kode}
              nama={m.nama}
              sks={m.sks}
              aksi={
                <button
                  type="button"
                  onClick={() => tambah(m)}
                  disabled={sudah || penuh || lewatBatas}
                >
                  {sudah ? "Sudah diambil" : "Ambil mata kuliah"}
                </button>
              }
            />
          );
        })}

      {!memuat && !galat && data && data.length === 0 && (
        <p>Tidak ada mata kuliah yang bisa ditampilkan.</p>
      )}
    </main>
  );
}

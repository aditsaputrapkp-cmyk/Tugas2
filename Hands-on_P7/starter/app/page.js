"use client";

import { useEffect, useState } from "react";
import KartuMatkul from "../components/KartuMatkul";
import { useKrs } from "../context/KrsContext";
import { ambilMatkul } from "../lib/matkul";

// Soal 1.2: jumlah kartu = 3 + (A mod 3), A = 8 -> 3 + 2 = 5 kartu.
const JUMLAH_KARTU = 3 + (8 % 3);

export default function Beranda() {
  const { tambah, sudahDiambil, totalSks, batasSks, penuh } = useKrs();

  const [matkul, setMatkul] = useState([]);
  const [memuat, setMemuat] = useState(true);
  const [galat, setGalat] = useState(null);

  useEffect(() => {
    let batal = false;

    ambilMatkul()
      .then((data) => {
        if (!batal) {
          setMatkul(data.slice(0, JUMLAH_KARTU));
          setGalat(null);
        }
      })
      .catch((e) => {
        if (!batal) setGalat(e.message);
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

      {galat && <p role="alert">Gagal memuat mata kuliah: {galat}</p>}

      {!memuat &&
        !galat &&
        matkul.map((m) => {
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

      {!memuat && !galat && matkul.length === 0 && (
        <p>Tidak ada mata kuliah yang bisa ditampilkan.</p>
      )}
    </main>
  );
}

"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { ambilMatkul } from "../../../lib/matkul";

export default function DetailMatkul() {
  const params = useParams();
  const kode = decodeURIComponent(String(params?.kode ?? ""));

  const [matkul, setMatkul] = useState(null);
  const [memuat, setMemuat] = useState(true);
  const [galat, setGalat] = useState(null);

  useEffect(() => {
    let batal = false;

    ambilMatkul()
      .then((data) => {
        if (batal) return;
        setMatkul(data.find((m) => m.kode === kode) ?? null);
        setGalat(null);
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
  }, [kode]);

  return (
    <main>
      <p>
        <Link href="/">Kembali ke daftar mata kuliah</Link>
      </p>

      <h1>Detail mata kuliah</h1>

      {memuat && <p>Memuat mata kuliah...</p>}

      {galat && <p role="alert">Gagal memuat mata kuliah: {galat}</p>}

      {!memuat && !galat && !matkul && (
        <p role="alert">Mata kuliah dengan kode {kode} tidak ditemukan.</p>
      )}

      {!memuat && !galat && matkul && (
        <table className="tabel">
          <tbody>
            <tr>
              <th scope="row">Kode</th>
              <td>{matkul.kode}</td>
            </tr>
            <tr>
              <th scope="row">Nama</th>
              <td>{matkul.nama}</td>
            </tr>
            <tr>
              <th scope="row">SKS</th>
              <td>{matkul.sks}</td>
            </tr>
          </tbody>
        </table>
      )}
    </main>
  );
}

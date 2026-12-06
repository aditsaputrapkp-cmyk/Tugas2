"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { BASE_API } from "../../../lib/matkul";

const URL_MATKUL = `${BASE_API}/matkul`;

export default function DetailMatkul() {
  const params = useParams();
  const kode = decodeURIComponent(String(params?.kode ?? ""));

  const [matkul, setMatkul] = useState(null);
  const [memuat, setMemuat] = useState(true);
  const [galat, setGalat] = useState(null);

  useEffect(() => {
    let batal = false;

    fetch(URL_MATKUL)
      .then((r) => {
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
        setMatkul(hasil.find((m) => m.kode === kode) ?? null);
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

      {galat && (
        <div role="alert">
          <p>Gagal memuat mata kuliah: {galat}</p>
          <p>
            Sumber data: <code>{URL_MATKUL}</code>
          </p>
        </div>
      )}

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

import Link from "next/link";
import styles from "./kartu.module.css";

export default function KartuMatkul({ kode, nama, sks, aksi }) {
  return (
    <article className={styles.kartu}>
      <h2 className={styles.judul}>
        <Link href={`/matkul/${encodeURIComponent(kode)}`}>{nama}</Link>
      </h2>
      <p className={styles.meta}>
        <span className={styles.kode}>{kode}</span>
        <span className={styles.sks}>{sks} SKS</span>
      </p>
      {aksi && <div className={styles.aksi}>{aksi}</div>}
    </article>
  );
}

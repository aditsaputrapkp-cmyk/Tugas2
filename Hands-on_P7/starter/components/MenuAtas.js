"use client";

import Link from "next/link";
import { useKrs } from "../context/KrsContext";

export default function MenuAtas() {
  const { totalSks, batasSks } = useKrs();

  return (
    <nav className="nav">
      <Link href="/">Beranda</Link>
      <Link href="/krs">KRS</Link>
      <span className="nav-total">
        Total {totalSks} / {batasSks} SKS
      </span>
    </nav>
  );
}

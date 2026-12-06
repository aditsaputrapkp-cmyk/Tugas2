"use client";

import { createContext, useContext, useMemo, useReducer } from "react";

export const BATAS_SKS = 20 + 7; // 20 + B, B = digit kedua dari belakang NIM (7)

const awal = { pilihan: [] };

function reducer(state, action) {
  switch (action.type) {
    case "tambah": {
      if (state.pilihan.some((m) => m.kode === action.matkul.kode)) return state;
      return { ...state, pilihan: [...state.pilihan, action.matkul] };
    }
    case "hapus":
      return { ...state, pilihan: state.pilihan.filter((m) => m.kode !== action.kode) };
    case "kosongkan":
      return awal;
    default:
      return state;
  }
}

const KrsContext = createContext(null);

export function KrsProvider({ children }) {
  const [state, dispatch] = useReducer(reducer, awal);

  const nilai = useMemo(() => {
    const totalSks = state.pilihan.reduce((jumlah, m) => jumlah + Number(m.sks), 0);
    return {
      pilihan: state.pilihan,
      totalSks,
      batasSks: BATAS_SKS,
      penuh: totalSks >= BATAS_SKS,
      sudahDiambil: (kode) => state.pilihan.some((m) => m.kode === kode),
      tambah: (matkul) => dispatch({ type: "tambah", matkul }),
      hapus: (kode) => dispatch({ type: "hapus", kode }),
      kosongkan: () => dispatch({ type: "kosongkan" }),
    };
  }, [state.pilihan]);

  return <KrsContext.Provider value={nilai}>{children}</KrsContext.Provider>;
}

export function useKrs() {
  const konteks = useContext(KrsContext);
  if (!konteks) {
    throw new Error("useKrs harus dipakai di dalam KrsProvider");
  }
  return konteks;
}

import { useState, useEffect } from "react";

export function useLocalStorage(key, nilaiAwal) {
  const [nilai, setNilai] = useState(() => {
    try {
      const tersimpan = localStorage.getItem(key);
      if (!tersimpan) {
        return nilaiAwal;
      }
      return JSON.parse(tersimpan);
    } catch {
      return nilaiAwal;
    }
  });

  useEffect(() => {
    try {
      localStorage.setItem(key, JSON.stringify(nilai));
    } catch {
      // Abaikan jika storage penuh atau tidak tersedia
    }
  }, [key, nilai]);

  return [nilai, setNilai];
}

import { useMemo } from "react";

export function useBookStats(daftarBuku) {
  return useMemo(() => {
    const total = daftarBuku.length;
    const milik = daftarBuku.filter((buku) => buku.status === "milik").length;
    const baca = daftarBuku.filter((buku) => buku.status === "baca").length;
    const beli = daftarBuku.filter((buku) => buku.status === "beli").length;

    const hitungPersen = (jumlah) => (total === 0 ? 0 : Math.round((jumlah / total) * 100));

    const penulisUnik = new Set(
      daftarBuku
        .map((buku) => buku.penulis.trim().toLowerCase())
        .filter((penulis) => penulis.length > 0)
    );

    return {
      total,
      milik,
      baca,
      beli,
      persenMilik: hitungPersen(milik),
      persenBaca: hitungPersen(baca),
      persenBeli: hitungPersen(beli),
      jumlahPenulisUnik: penulisUnik.size
    };
  }, [daftarBuku]);
}

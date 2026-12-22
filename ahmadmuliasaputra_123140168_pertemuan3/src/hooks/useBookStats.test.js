import { describe, it, expect } from "vitest";
import { renderHook } from "@testing-library/react";
import { useBookStats } from "./useBookStats";

describe("useBookStats", () => {
  it("mengembalikan nilai nol dan persentase 0 ketika daftar buku kosong", () => {
    const { result } = renderHook(() => useBookStats([]));

    expect(result.current).toEqual({
      total: 0,
      milik: 0,
      baca: 0,
      beli: 0,
      persenMilik: 0,
      persenBaca: 0,
      persenBeli: 0,
      jumlahPenulisUnik: 0
    });
  });

  it("menghitung jumlah per status, persentase, dan penulis unik dengan benar", () => {
    const daftarBuku = [
      { id: 1, judul: "Clean Code", penulis: "Robert C. Martin", status: "milik" },
      { id: 2, judul: "Clean Architecture", penulis: "robert c. martin", status: "milik" },
      { id: 3, judul: "Laskar Pelangi", penulis: "Andrea Hirata", status: "baca" },
      { id: 4, judul: "Pragmatic Programmer", penulis: "David Thomas", status: "beli" }
    ];

    const { result } = renderHook(() => useBookStats(daftarBuku));

    expect(result.current.total).toBe(4);
    expect(result.current.milik).toBe(2);
    expect(result.current.baca).toBe(1);
    expect(result.current.beli).toBe(1);
    expect(result.current.persenMilik).toBe(50);
    expect(result.current.persenBaca).toBe(25);
    expect(result.current.persenBeli).toBe(25);
    expect(result.current.jumlahPenulisUnik).toBe(3);
  });
});

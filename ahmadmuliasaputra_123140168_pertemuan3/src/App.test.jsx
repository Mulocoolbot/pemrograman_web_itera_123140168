import { describe, it, expect, beforeEach } from "vitest";
import { render, screen, fireEvent } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { App } from "./App";

function renderApp(initialRoute = "/") {
  return render(
    <MemoryRouter initialEntries={[initialRoute]}>
      <App />
    </MemoryRouter>
  );
}

function tambahBukuViaForm({ judul, penulis, status = "milik" }) {
  fireEvent.change(screen.getByLabelText("Judul Buku"), { target: { value: judul } });
  fireEvent.change(screen.getByLabelText("Penulis"), { target: { value: penulis } });
  fireEvent.change(screen.getByLabelText("Status Buku"), { target: { value: status } });
  fireEvent.click(screen.getByRole("button", { name: "Tambah Buku" }));
}

describe("Manajemen Buku Pribadi", () => {
  beforeEach(() => {
    localStorage.clear();
  });

  it("menampilkan pesan error validasi ketika form disubmit kosong", () => {
    renderApp();

    fireEvent.click(screen.getByRole("button", { name: "Tambah Buku" }));

    expect(screen.getByText("Judul buku wajib diisi.")).toBeInTheDocument();
    expect(screen.getByText("Nama penulis wajib diisi.")).toBeInTheDocument();
  });

  it("menambahkan buku baru ke daftar dan menyimpannya ke localStorage", () => {
    renderApp();

    tambahBukuViaForm({
      judul: "Clean Code",
      penulis: "Robert C. Martin",
      status: "milik"
    });

    expect(screen.getByText("Clean Code")).toBeInTheDocument();
    expect(screen.getByText("Penulis: Robert C. Martin")).toBeInTheDocument();
    expect(screen.getByText("Menampilkan 1 dari 1 buku")).toBeInTheDocument();

    const tersimpan = JSON.parse(localStorage.getItem("daftar_buku_123140168"));
    expect(tersimpan).toHaveLength(1);
    expect(tersimpan[0].judul).toBe("Clean Code");
  });

  it("mengedit data buku yang sudah ada", () => {
    renderApp();

    tambahBukuViaForm({
      judul: "Buku Lama",
      penulis: "Penulis A",
      status: "beli"
    });

    fireEvent.click(screen.getByRole("button", { name: "Edit" }));
    fireEvent.change(screen.getByLabelText("Judul Buku"), {
      target: { value: "Buku Diperbarui" }
    });
    fireEvent.change(screen.getByLabelText("Status Buku"), {
      target: { value: "baca" }
    });
    fireEvent.click(screen.getByRole("button", { name: "Simpan Perubahan" }));

    expect(screen.getByText("Buku Diperbarui")).toBeInTheDocument();
    expect(screen.queryByText("Buku Lama")).not.toBeInTheDocument();
    expect(screen.getByText("Sedang Dibaca", { selector: ".status-badge" })).toBeInTheDocument();
  });

  it("menghapus buku dari daftar", () => {
    renderApp();

    tambahBukuViaForm({
      judul: "Laskar Pelangi",
      penulis: "Andrea Hirata",
      status: "milik"
    });

    fireEvent.click(screen.getByRole("button", { name: "Hapus" }));

    expect(screen.queryByText("Laskar Pelangi")).not.toBeInTheDocument();
    expect(
      screen.getByText(/Belum ada buku di koleksi pribadimu/i)
    ).toBeInTheDocument();
  });

  it("memfilter buku berdasarkan status dan kata kunci pencarian", () => {
    renderApp();

    tambahBukuViaForm({ judul: "Clean Code", penulis: "Robert C. Martin", status: "milik" });
    tambahBukuViaForm({ judul: "Laskar Pelangi", penulis: "Andrea Hirata", status: "baca" });
    tambahBukuViaForm({ judul: "Bumi", penulis: "Tere Liye", status: "beli" });

    fireEvent.click(screen.getByRole("button", { name: "Sedang Dibaca" }));
    expect(screen.getByText("Laskar Pelangi")).toBeInTheDocument();
    expect(screen.queryByText("Clean Code")).not.toBeInTheDocument();
    expect(screen.getByText("Menampilkan 1 dari 3 buku")).toBeInTheDocument();

    fireEvent.click(screen.getByRole("button", { name: "Semua" }));
    fireEvent.change(screen.getByLabelText("Cari Judul atau Penulis"), {
      target: { value: "tere" }
    });
    expect(screen.getByText("Bumi")).toBeInTheDocument();
    expect(screen.queryByText("Laskar Pelangi")).not.toBeInTheDocument();
  });

  it("menampilkan statistik buku pada halaman /stats", () => {
    renderApp();

    tambahBukuViaForm({ judul: "Clean Code", penulis: "Robert C. Martin", status: "milik" });
    tambahBukuViaForm({ judul: "Laskar Pelangi", penulis: "Andrea Hirata", status: "baca" });

    fireEvent.click(screen.getByRole("link", { name: "Statistik" }));

    expect(screen.getByText("Distribusi Status Koleksi")).toBeInTheDocument();
    expect(screen.getAllByText("1 buku (50%)", { selector: "span" })).toHaveLength(2);
    expect(screen.getAllByRole("progressbar")).toHaveLength(3);
  });
});

import { useState, useEffect, useCallback } from "react";
import { ambilKategori, tambahKategori, hapusKategori } from "../api";

export function CategoriesPage() {
  const [kategoriList, setKategoriList] = useState([]);
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [info, setInfo] = useState("");

  const muatKategori = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const res = await ambilKategori();
      setKategoriList(res.data || []);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    muatKategori();
  }, [muatKategori]);

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError("");
    setInfo("");

    if (name.trim().length < 2) {
      setError("Nama kategori minimal 2 karakter.");
      return;
    }

    try {
      await tambahKategori({
        name: name.trim(),
        description: description.trim() || null
      });
      setName("");
      setDescription("");
      setInfo("Kategori baru berhasil ditambahkan.");
      await muatKategori();
    } catch (err) {
      setError(err.message);
    }
  };

  const handleHapus = async (kat) => {
    setError("");
    setInfo("");
    try {
      await hapusKategori(kat.id);
      setInfo(`Kategori "${kat.name}" berhasil dihapus.`);
      await muatKategori();
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <main className="grid grid-cols-1 items-start gap-6 lg:grid-cols-[340px_1fr]">
      <section className="rounded-xl border border-slate-200 bg-white p-5 shadow-[0_1px_2px_rgba(0,0,0,0.04)]">
        <h2 className="mb-4 text-base font-semibold text-slate-900">Tambah Kategori</h2>
        <form onSubmit={handleSubmit} noValidate className="space-y-4">
          <div>
            <label htmlFor="cat-name" className="mb-1.5 block text-sm font-medium text-slate-700">
              Nama Kategori
            </label>
            <input
              id="cat-name"
              type="text"
              value={name}
              placeholder="Contoh: Aksesoris"
              onChange={(e) => setName(e.target.value)}
              className="min-h-11 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus-visible:border-blue-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600/20"
            />
          </div>

          <div>
            <label htmlFor="cat-desc" className="mb-1.5 block text-sm font-medium text-slate-700">
              Deskripsi (Opsional)
            </label>
            <textarea
              id="cat-desc"
              rows={3}
              value={description}
              placeholder="Keterangan singkat kategori"
              onChange={(e) => setDescription(e.target.value)}
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus-visible:border-blue-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600/20"
            />
          </div>

          <button
            type="submit"
            className="min-h-11 w-full rounded-lg bg-blue-600 px-4 py-2 text-sm font-semibold text-white transition-all duration-150 hover:bg-blue-700 active:scale-[0.99] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600 focus-visible:ring-offset-2"
          >
            Simpan Kategori
          </button>
        </form>
      </section>

      <section className="rounded-xl border border-slate-200 bg-white p-5 shadow-[0_1px_2px_rgba(0,0,0,0.04)]">
        <h2 className="mb-4 text-base font-semibold text-slate-900">Daftar Kategori</h2>

        {info && (
          <p className="mb-4 rounded-lg border border-emerald-200 bg-emerald-50 px-3 py-2 text-sm text-emerald-800">
            {info}
          </p>
        )}
        {error && (
          <p role="alert" className="mb-4 rounded-lg border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-700">
            {error}
          </p>
        )}

        {loading ? (
          <div className="space-y-3">
            {[1, 2, 3].map((i) => (
              <div key={i} className="h-16 animate-pulse rounded-lg bg-slate-100" />
            ))}
          </div>
        ) : kategoriList.length === 0 ? (
          <p className="rounded-lg border border-dashed border-slate-300 px-4 py-8 text-center text-sm text-slate-500">
            Belum ada kategori tersimpan.
          </p>
        ) : (
          <ul className="divide-y divide-slate-200">
            {kategoriList.map((kat) => (
              <li key={kat.id} className="flex flex-wrap items-center justify-between gap-3 py-3.5">
                <div>
                  <div className="flex items-center gap-2">
                    <h3 className="text-sm font-semibold text-slate-900">{kat.name}</h3>
                    <span className="rounded-full bg-slate-100 px-2.5 py-0.5 text-xs font-medium tabular-nums text-slate-600">
                      {kat.product_count} produk
                    </span>
                  </div>
                  <p className="mt-0.5 text-xs text-slate-500">
                    {kat.description || "Tanpa deskripsi."}
                  </p>
                </div>
                <button
                  type="button"
                  onClick={() => handleHapus(kat)}
                  className="min-h-9 rounded-md border border-red-200 bg-red-50 px-3 py-1 text-xs font-medium text-red-700 hover:bg-red-100 active:scale-[0.98]"
                >
                  Hapus
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>
    </main>
  );
}

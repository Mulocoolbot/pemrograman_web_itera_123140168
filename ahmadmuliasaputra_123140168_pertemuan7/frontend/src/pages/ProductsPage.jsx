import { useState, useEffect, useCallback } from "react";
import { ambilKategori, ambilProduk, tambahProduk, ubahProduk, hapusProduk } from "../api";
import { ProductForm } from "../components/ProductForm";
import { ProductTable } from "../components/ProductTable";

export function ProductsPage() {
  const [kategoriList, setKategoriList] = useState([]);
  const [produkList, setProdukList] = useState([]);
  const [filterKategori, setFilterKategori] = useState("");
  const [produkDiedit, setProdukDiedit] = useState(null);
  const [loading, setLoading] = useState(true);
  const [sedangSimpan, setSedangSimpan] = useState(false);
  const [errorFetch, setErrorFetch] = useState("");
  const [infoPesan, setInfoPesan] = useState("");

  const muatData = useCallback(async (katId = filterKategori) => {
    setLoading(true);
    setErrorFetch("");
    try {
      const [resKategori, resProduk] = await Promise.all([
        ambilKategori(),
        ambilProduk(katId)
      ]);
      setKategoriList(resKategori.data || []);
      setProdukList(resProduk.data || []);
    } catch (err) {
      setErrorFetch(err.message || "Gagal terhubung ke API backend.");
    } finally {
      setLoading(false);
    }
  }, [filterKategori]);

  useEffect(() => {
    muatData(filterKategori);
  }, [filterKategori, muatData]);

  const handleSimpan = async (payload) => {
    setSedangSimpan(true);
    setInfoPesan("");
    try {
      if (produkDiedit) {
        await ubahProduk(produkDiedit.id, payload);
        setInfoPesan(`Produk "${payload.name}" berhasil diperbarui.`);
        setProdukDiedit(null);
      } else {
        await tambahProduk(payload);
        setInfoPesan(`Produk "${payload.name}" berhasil ditambahkan.`);
      }
      await muatData(filterKategori);
    } finally {
      setSedangSimpan(false);
    }
  };

  const handleHapus = async (produk) => {
    setErrorFetch("");
    setInfoPesan("");
    try {
      await hapusProduk(produk.id);
      if (produkDiedit && produkDiedit.id === produk.id) {
        setProdukDiedit(null);
      }
      setInfoPesan(`Produk "${produk.name}" berhasil dihapus.`);
      await muatData(filterKategori);
    } catch (err) {
      setErrorFetch(err.message);
    }
  };

  return (
    <main className="grid grid-cols-1 items-start gap-6 lg:grid-cols-[340px_1fr]">
      <ProductForm
        kategoriList={kategoriList}
        produkDiedit={produkDiedit}
        onSimpan={handleSimpan}
        onBatalEdit={() => setProdukDiedit(null)}
        sedangSimpan={sedangSimpan}
      />

      <section className="rounded-xl border border-slate-200 bg-white p-5 shadow-[0_1px_2px_rgba(0,0,0,0.04)]">
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="text-base font-semibold text-slate-900">Daftar Produk</h2>
            <p className="text-xs tabular-nums text-slate-500">
              {produkList.length} produk ditampilkan dari API v1
            </p>
          </div>

          <div className="flex items-center gap-2">
            <label htmlFor="filter-kategori" className="text-sm font-medium text-slate-600">
              Kategori:
            </label>
            <select
              id="filter-kategori"
              value={filterKategori}
              onChange={(e) => setFilterKategori(e.target.value)}
              className="min-h-10 rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-sm text-slate-900 focus-visible:border-blue-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600/20"
            >
              <option value="">Semua Kategori</option>
              {kategoriList.map((kat) => (
                <option key={kat.id} value={kat.id}>
                  {kat.name} ({kat.product_count})
                </option>
              ))}
            </select>
          </div>
        </div>

        {infoPesan && (
          <p className="mb-4 rounded-lg border border-emerald-200 bg-emerald-50 px-3 py-2 text-sm text-emerald-800">
            {infoPesan}
          </p>
        )}

        {errorFetch ? (
          <div role="alert" className="rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">
            <p className="font-medium">{errorFetch}</p>
            <p className="mt-1 text-red-600">
              Pastikan server Pyramid berjalan di http://localhost:6543.
            </p>
            <button
              type="button"
              onClick={() => muatData(filterKategori)}
              className="mt-3 min-h-9 rounded-md border border-red-300 bg-white px-3 py-1.5 text-xs font-semibold text-red-700 hover:bg-red-100"
            >
              Coba Lagi
            </button>
          </div>
        ) : (
          <ProductTable
            produkList={produkList}
            loading={loading}
            onEdit={setProdukDiedit}
            onHapus={handleHapus}
          />
        )}
      </section>
    </main>
  );
}

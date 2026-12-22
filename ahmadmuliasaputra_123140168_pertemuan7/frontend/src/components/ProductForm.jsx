import { useState, useEffect } from "react";

export function ProductForm({ kategoriList, produkDiedit, onSimpan, onBatalEdit, sedangSimpan }) {
  const [name, setName] = useState("");
  const [price, setPrice] = useState("");
  const [stock, setStock] = useState("0");
  const [categoryId, setCategoryId] = useState("");
  const [errorLokal, setErrorLokal] = useState("");

  useEffect(() => {
    if (produkDiedit) {
      setName(produkDiedit.name);
      setPrice(String(produkDiedit.price));
      setStock(String(produkDiedit.stock));
      setCategoryId(String(produkDiedit.category_id));
      setErrorLokal("");
    } else {
      setName("");
      setPrice("");
      setStock("0");
      setCategoryId(kategoriList.length > 0 ? String(kategoriList[0].id) : "");
      setErrorLokal("");
    }
  }, [produkDiedit, kategoriList]);

  const handleSubmit = async (event) => {
    event.preventDefault();
    setErrorLokal("");

    const namaBersih = name.trim();
    const hargaNum = Number(price);
    const stokNum = Number(stock);
    const kategoriNum = Number(categoryId);

    if (namaBersih.length < 2) {
      setErrorLokal("Nama produk minimal 2 karakter.");
      return;
    }
    if (!Number.isFinite(hargaNum) || hargaNum <= 0) {
      setErrorLokal("Harga harus berupa angka lebih besar dari 0.");
      return;
    }
    if (!Number.isInteger(stokNum) || stokNum < 0) {
      setErrorLokal("Stok harus berupa bilangan bulat minimal 0.");
      return;
    }
    if (!Number.isInteger(kategoriNum) || kategoriNum < 1) {
      setErrorLokal("Pilih kategori produk terlebih dahulu.");
      return;
    }

    try {
      await onSimpan({
        name: namaBersih,
        price: hargaNum,
        stock: stokNum,
        category_id: kategoriNum
      });
      if (!produkDiedit) {
        setName("");
        setPrice("");
        setStock("0");
      }
    } catch (err) {
      setErrorLokal(err.message);
    }
  };

  return (
    <section className="rounded-xl border border-slate-200 bg-white p-5 shadow-[0_1px_2px_rgba(0,0,0,0.04)]">
      <h2 className="mb-4 text-base font-semibold text-slate-900">
        {produkDiedit ? "Edit Produk" : "Tambah Produk"}
      </h2>

      <form onSubmit={handleSubmit} noValidate className="space-y-4">
        <div>
          <label htmlFor="prod-name" className="mb-1.5 block text-sm font-medium text-slate-700">
            Nama Produk
          </label>
          <input
            id="prod-name"
            type="text"
            value={name}
            placeholder="Contoh: Keyboard Mekanikal"
            onChange={(e) => setName(e.target.value)}
            className="min-h-11 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus-visible:border-blue-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600/20"
          />
        </div>

        <div className="grid grid-cols-2 gap-3">
          <div>
            <label htmlFor="prod-price" className="mb-1.5 block text-sm font-medium text-slate-700">
              Harga (Rp)
            </label>
            <input
              id="prod-price"
              type="number"
              min="1"
              step="500"
              value={price}
              placeholder="150000"
              onChange={(e) => setPrice(e.target.value)}
              className="min-h-11 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm tabular-nums text-slate-900 focus-visible:border-blue-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600/20"
            />
          </div>

          <div>
            <label htmlFor="prod-stock" className="mb-1.5 block text-sm font-medium text-slate-700">
              Stok
            </label>
            <input
              id="prod-stock"
              type="number"
              min="0"
              step="1"
              value={stock}
              onChange={(e) => setStock(e.target.value)}
              className="min-h-11 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm tabular-nums text-slate-900 focus-visible:border-blue-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600/20"
            />
          </div>
        </div>

        <div>
          <label htmlFor="prod-category" className="mb-1.5 block text-sm font-medium text-slate-700">
            Kategori
          </label>
          <select
            id="prod-category"
            value={categoryId}
            onChange={(e) => setCategoryId(e.target.value)}
            disabled={kategoriList.length === 0}
            className="min-h-11 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus-visible:border-blue-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600/20 disabled:opacity-50"
          >
            {kategoriList.length === 0 && <option value="">Belum ada kategori</option>}
            {kategoriList.map((kat) => (
              <option key={kat.id} value={kat.id}>
                {kat.name}
              </option>
            ))}
          </select>
        </div>

        {errorLokal && (
          <p role="alert" className="rounded-lg border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-700">
            {errorLokal}
          </p>
        )}

        <div className="flex flex-col gap-2 pt-1">
          <button
            type="submit"
            disabled={sedangSimpan || kategoriList.length === 0}
            className="min-h-11 w-full rounded-lg bg-blue-600 px-4 py-2 text-sm font-semibold text-white transition-all duration-150 hover:bg-blue-700 active:scale-[0.99] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600 focus-visible:ring-offset-2 disabled:opacity-50"
          >
            {sedangSimpan
              ? "Menyimpan..."
              : produkDiedit
              ? "Simpan Perubahan"
              : "Tambah Produk"}
          </button>

          {produkDiedit && (
            <button
              type="button"
              onClick={onBatalEdit}
              className="min-h-11 w-full rounded-lg border border-slate-300 bg-slate-100 px-4 py-2 text-sm font-semibold text-slate-700 transition-all duration-150 hover:bg-slate-200 active:scale-[0.99] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600 focus-visible:ring-offset-2"
            >
              Batal Edit
            </button>
          )}
        </div>
      </form>
    </section>
  );
}

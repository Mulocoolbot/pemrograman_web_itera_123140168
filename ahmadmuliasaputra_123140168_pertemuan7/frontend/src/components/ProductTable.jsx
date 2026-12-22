const formatRupiah = (angka) =>
  new Intl.NumberFormat("id-ID", {
    style: "currency",
    currency: "IDR",
    minimumFractionDigits: 0,
    maximumFractionDigits: 0
  }).format(angka);

export function ProductTable({ produkList, loading, onEdit, onHapus }) {
  if (loading) {
    return (
      <div className="space-y-3" aria-busy="true" aria-label="Memuat daftar produk">
        {[1, 2, 3, 4].map((baris) => (
          <div key={baris} className="h-12 animate-pulse rounded-lg bg-slate-100" />
        ))}
      </div>
    );
  }

  if (produkList.length === 0) {
    return (
      <div className="rounded-lg border border-dashed border-slate-300 px-4 py-10 text-center text-sm text-slate-500">
        Belum ada produk yang sesuai. Tambahkan produk baru melalui formulir di sebelah kiri.
      </div>
    );
  }

  return (
    <div className="overflow-x-auto">
      <table className="w-full border-collapse text-left text-sm">
        <thead>
          <tr className="border-b border-slate-200 bg-slate-50 text-xs font-semibold uppercase tracking-wide text-slate-500">
            <th className="px-3 py-3 text-center">No</th>
            <th className="px-3 py-3">Nama Produk</th>
            <th className="px-3 py-3">Kategori</th>
            <th className="px-3 py-3 text-right">Harga</th>
            <th className="px-3 py-3 text-center">Stok</th>
            <th className="px-3 py-3 text-center">Aksi</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-200">
          {produkList.map((produk, indeks) => (
            <tr key={produk.id} className="transition-colors hover:bg-slate-50">
              <td className="px-3 py-3 text-center tabular-nums text-slate-500">{indeks + 1}</td>
              <td className="px-3 py-3 font-medium text-slate-900">{produk.name}</td>
              <td className="px-3 py-3">
                <span className="inline-flex whitespace-nowrap rounded-full border border-blue-200 bg-blue-50 px-2.5 py-0.5 text-xs font-medium text-blue-700">
                  {produk.category?.name || "-"}
                </span>
              </td>
              <td className="whitespace-nowrap px-3 py-3 text-right tabular-nums text-slate-800">
                {formatRupiah(produk.price)}
              </td>
              <td className="px-3 py-3 text-center tabular-nums text-slate-700">{produk.stock}</td>
              <td className="px-3 py-3">
                <div className="flex justify-center gap-2">
                  <button
                    type="button"
                    onClick={() => onEdit(produk)}
                    className="min-h-9 rounded-md border border-slate-300 bg-slate-100 px-3 py-1 text-xs font-medium text-slate-700 transition-colors hover:bg-slate-200 active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-blue-600"
                  >
                    Edit
                  </button>
                  <button
                    type="button"
                    onClick={() => onHapus(produk)}
                    className="min-h-9 rounded-md border border-red-200 bg-red-50 px-3 py-1 text-xs font-medium text-red-700 transition-colors hover:bg-red-100 active:scale-[0.98] focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-red-600"
                  >
                    Hapus
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

import { NavLink, Routes, Route } from "react-router-dom";
import { ProductsPage } from "./pages/ProductsPage";
import { CategoriesPage } from "./pages/CategoriesPage";

export function App() {
  const navClass = ({ isActive }) =>
    isActive
      ? "inline-flex min-h-10 items-center rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white transition-colors"
      : "inline-flex min-h-10 items-center rounded-lg border border-slate-300 bg-white px-4 py-2 text-sm font-medium text-slate-700 transition-colors hover:bg-slate-100";

  return (
    <div className="mx-auto max-w-6xl px-4 py-6 sm:px-6">
      <header className="mb-6 flex flex-wrap items-center justify-between gap-4 border-b border-slate-200 pb-4">
        <div>
          <h1 className="text-xl font-bold tracking-tight text-slate-900">
            Manajemen Produk &amp; Kategori
          </h1>
          <p className="mt-0.5 text-sm text-slate-600">
            Frontend React Bonus - Praktikum PAW Pertemuan 7 (Ahmad Mulia Saputra - 123140168)
          </p>
        </div>

        <nav className="flex gap-2" aria-label="Navigasi utama">
          <NavLink to="/" end className={navClass}>
            Produk
          </NavLink>
          <NavLink to="/categories" className={navClass}>
            Kategori
          </NavLink>
        </nav>
      </header>

      <Routes>
        <Route path="/" element={<ProductsPage />} />
        <Route path="/categories" element={<CategoriesPage />} />
      </Routes>
    </div>
  );
}

export default App;

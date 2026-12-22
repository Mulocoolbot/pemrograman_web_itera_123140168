import { NavLink, Routes, Route } from "react-router-dom";
import { BookProvider } from "./context/BookContext";
import { Home } from "./pages/Home/Home";
import { Stats } from "./pages/Stats/Stats";

export function App() {
  return (
    <BookProvider>
      <div className="container">
        <header className="page-header">
          <div>
            <h1>Manajemen Buku Pribadi</h1>
            <p className="subtitle">
              Praktikum PAW Pertemuan 3 - Ahmad Mulia Saputra (123140168)
            </p>
          </div>
          <nav className="main-nav" aria-label="Navigasi utama">
            <NavLink
              to="/"
              end
              className={({ isActive }) => (isActive ? "nav-link nav-aktif" : "nav-link")}
            >
              Beranda
            </NavLink>
            <NavLink
              to="/stats"
              className={({ isActive }) => (isActive ? "nav-link nav-aktif" : "nav-link")}
            >
              Statistik
            </NavLink>
          </nav>
        </header>

        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/stats" element={<Stats />} />
        </Routes>
      </div>
    </BookProvider>
  );
}

export default App;

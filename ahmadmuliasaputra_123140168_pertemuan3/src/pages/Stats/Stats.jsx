import { Link } from "react-router-dom";
import { useBooks } from "../../context/BookContext";
import { useBookStats } from "../../hooks/useBookStats";

export function Stats() {
  const { daftarBuku } = useBooks();
  const {
    total,
    milik,
    baca,
    beli,
    persenMilik,
    persenBaca,
    persenBeli,
    jumlahPenulisUnik
  } = useBookStats(daftarBuku);

  const distribusi = [
    { label: "Sudah Dimiliki", jumlah: milik, persen: persenMilik, kelas: "bar-milik" },
    { label: "Sedang Dibaca", jumlah: baca, persen: persenBaca, kelas: "bar-baca" },
    { label: "Ingin Dibeli", jumlah: beli, persen: persenBeli, kelas: "bar-beli" }
  ];

  return (
    <main className="stats-page">
      <section className="stats-grid" aria-label="Ringkasan jumlah buku">
        <article className="card stat-card">
          <span className="stat-label">Total Buku</span>
          <strong className="stat-value angka">{total}</strong>
        </article>
        <article className="card stat-card">
          <span className="stat-label">Sudah Dimiliki</span>
          <strong className="stat-value angka text-milik">{milik}</strong>
        </article>
        <article className="card stat-card">
          <span className="stat-label">Sedang Dibaca</span>
          <strong className="stat-value angka text-baca">{baca}</strong>
        </article>
        <article className="card stat-card">
          <span className="stat-label">Ingin Dibeli</span>
          <strong className="stat-value angka text-beli">{beli}</strong>
        </article>
        <article className="card stat-card">
          <span className="stat-label">Penulis Unik</span>
          <strong className="stat-value angka">{jumlahPenulisUnik}</strong>
        </article>
      </section>

      <section className="card" aria-labelledby="judul-distribusi">
        <h2 id="judul-distribusi" className="card-title">
          Distribusi Status Koleksi
        </h2>
        {total === 0 ? (
          <div className="empty-state">
            <p>Belum ada data buku untuk dihitung statistiknya.</p>
            <Link to="/" className="btn btn-primary btn-inline">
              Tambah Buku Sekarang
            </Link>
          </div>
        ) : (
          <div className="progress-list">
            {distribusi.map((item) => (
              <div key={item.label} className="progress-item">
                <div className="progress-header">
                  <span>{item.label}</span>
                  <span className="angka">
                    {item.jumlah} buku ({item.persen}%)
                  </span>
                </div>
                <div
                  className="progress-track"
                  role="progressbar"
                  aria-label={item.label}
                  aria-valuenow={item.persen}
                  aria-valuemin={0}
                  aria-valuemax={100}
                >
                  <div
                    className={`progress-fill ${item.kelas}`}
                    style={{ width: `${item.persen}%` }}
                  />
                </div>
              </div>
            ))}
          </div>
        )}
      </section>
    </main>
  );
}

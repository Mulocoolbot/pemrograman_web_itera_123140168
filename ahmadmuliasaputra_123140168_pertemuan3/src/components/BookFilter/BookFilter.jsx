import PropTypes from "prop-types";

const OPSI_FILTER = [
  { nilai: "semua", label: "Semua" },
  { nilai: "milik", label: "Sudah Dimiliki" },
  { nilai: "baca", label: "Sedang Dibaca" },
  { nilai: "beli", label: "Ingin Dibeli" }
];

export function BookFilter({
  statusAktif,
  onUbahStatus,
  kataKunci,
  onUbahKataKunci,
  jumlahTampil,
  totalBuku
}) {
  return (
    <div className="filter-panel">
      <div className="form-group filter-search">
        <label htmlFor="cari-buku">Cari Judul atau Penulis</label>
        <input
          id="cari-buku"
          type="search"
          value={kataKunci}
          placeholder="Ketik judul atau nama penulis..."
          onChange={(event) => onUbahKataKunci(event.target.value)}
        />
      </div>

      <div className="filter-bar">
        <div className="filter-buttons" role="group" aria-label="Filter status buku">
          {OPSI_FILTER.map((opsi) => {
            const aktif = statusAktif === opsi.nilai;
            return (
              <button
                key={opsi.nilai}
                type="button"
                aria-pressed={aktif}
                className={aktif ? "chip-btn chip-aktif" : "chip-btn"}
                onClick={() => onUbahStatus(opsi.nilai)}
              >
                {opsi.label}
              </button>
            );
          })}
        </div>
        <span className="filter-info angka">
          Menampilkan {jumlahTampil} dari {totalBuku} buku
        </span>
      </div>
    </div>
  );
}

BookFilter.propTypes = {
  statusAktif: PropTypes.oneOf(["semua", "milik", "baca", "beli"]).isRequired,
  onUbahStatus: PropTypes.func.isRequired,
  kataKunci: PropTypes.string.isRequired,
  onUbahKataKunci: PropTypes.func.isRequired,
  jumlahTampil: PropTypes.number.isRequired,
  totalBuku: PropTypes.number.isRequired
};

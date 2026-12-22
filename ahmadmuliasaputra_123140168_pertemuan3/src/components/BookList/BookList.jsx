import PropTypes from "prop-types";
import { LABEL_STATUS } from "../../context/BookContext";

export function BookList({ daftarBuku, onEdit, onHapus, sedangFilter = false }) {
  if (daftarBuku.length === 0) {
    return (
      <div className="empty-state">
        {sedangFilter
          ? "Tidak ada buku yang cocok dengan filter atau pencarian saat ini."
          : "Belum ada buku di koleksi pribadimu. Tambahkan buku melalui form di sebelah kiri."}
      </div>
    );
  }

  return (
    <ul className="book-list">
      {daftarBuku.map((buku) => (
        <li key={buku.id} className="book-item">
          <div className="book-info">
            <div className="book-heading">
              <h3 className="book-title">{buku.judul}</h3>
              <span className={`status-badge badge-${buku.status}`}>
                {LABEL_STATUS[buku.status]}
              </span>
            </div>
            <p className="book-author">Penulis: {buku.penulis}</p>
          </div>
          <div className="book-actions">
            <button
              type="button"
              className="btn btn-sm btn-secondary"
              onClick={() => onEdit(buku)}
            >
              Edit
            </button>
            <button
              type="button"
              className="btn btn-sm btn-danger"
              onClick={() => onHapus(buku.id)}
            >
              Hapus
            </button>
          </div>
        </li>
      ))}
    </ul>
  );
}

BookList.propTypes = {
  daftarBuku: PropTypes.arrayOf(
    PropTypes.shape({
      id: PropTypes.number.isRequired,
      judul: PropTypes.string.isRequired,
      penulis: PropTypes.string.isRequired,
      status: PropTypes.oneOf(["milik", "baca", "beli"]).isRequired
    })
  ).isRequired,
  onEdit: PropTypes.func.isRequired,
  onHapus: PropTypes.func.isRequired,
  sedangFilter: PropTypes.bool
};

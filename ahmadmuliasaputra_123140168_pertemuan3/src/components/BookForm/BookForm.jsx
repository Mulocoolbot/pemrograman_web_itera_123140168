import { useState, useEffect } from "react";
import PropTypes from "prop-types";

export function BookForm({ onSimpan, bukuDiedit = null, onBatalEdit = () => {} }) {
  const [judul, setJudul] = useState("");
  const [penulis, setPenulis] = useState("");
  const [status, setStatus] = useState("milik");
  const [errors, setErrors] = useState({ judul: "", penulis: "" });

  useEffect(() => {
    if (bukuDiedit) {
      setJudul(bukuDiedit.judul);
      setPenulis(bukuDiedit.penulis);
      setStatus(bukuDiedit.status);
      setErrors({ judul: "", penulis: "" });
    } else {
      setJudul("");
      setPenulis("");
      setStatus("milik");
      setErrors({ judul: "", penulis: "" });
    }
  }, [bukuDiedit]);

  const handleSubmit = (event) => {
    event.preventDefault();

    const judulBersih = judul.trim();
    const penulisBersih = penulis.trim();
    const errorBaru = { judul: "", penulis: "" };

    if (!judulBersih) {
      errorBaru.judul = "Judul buku wajib diisi.";
    }
    if (!penulisBersih) {
      errorBaru.penulis = "Nama penulis wajib diisi.";
    }

    if (errorBaru.judul || errorBaru.penulis) {
      setErrors(errorBaru);
      return;
    }

    onSimpan({
      judul: judulBersih,
      penulis: penulisBersih,
      status
    });

    if (!bukuDiedit) {
      setJudul("");
      setPenulis("");
      setStatus("milik");
    }
    setErrors({ judul: "", penulis: "" });
  };

  return (
    <section className="card" aria-labelledby="judul-form-buku">
      <h2 id="judul-form-buku" className="card-title">
        {bukuDiedit ? "Edit Buku" : "Tambah Buku"}
      </h2>
      <form onSubmit={handleSubmit} noValidate>
        <div className="form-group">
          <label htmlFor="input-judul">Judul Buku</label>
          <input
            id="input-judul"
            type="text"
            value={judul}
            placeholder="Contoh: Clean Code"
            className={errors.judul ? "input-error" : ""}
            onChange={(event) => {
              setJudul(event.target.value);
              if (errors.judul) setErrors((prev) => ({ ...prev, judul: "" }));
            }}
          />
          <small className="error-text" role="alert">
            {errors.judul}
          </small>
        </div>

        <div className="form-group">
          <label htmlFor="input-penulis">Penulis</label>
          <input
            id="input-penulis"
            type="text"
            value={penulis}
            placeholder="Contoh: Robert C. Martin"
            className={errors.penulis ? "input-error" : ""}
            onChange={(event) => {
              setPenulis(event.target.value);
              if (errors.penulis) setErrors((prev) => ({ ...prev, penulis: "" }));
            }}
          />
          <small className="error-text" role="alert">
            {errors.penulis}
          </small>
        </div>

        <div className="form-group">
          <label htmlFor="input-status">Status Buku</label>
          <select
            id="input-status"
            value={status}
            onChange={(event) => setStatus(event.target.value)}
          >
            <option value="milik">Sudah Dimiliki</option>
            <option value="baca">Sedang Dibaca</option>
            <option value="beli">Ingin Dibeli</option>
          </select>
        </div>

        <div className="form-actions">
          <button type="submit" className="btn btn-primary btn-full">
            {bukuDiedit ? "Simpan Perubahan" : "Tambah Buku"}
          </button>
          {bukuDiedit && (
            <button
              type="button"
              className="btn btn-secondary btn-full"
              onClick={onBatalEdit}
            >
              Batal Edit
            </button>
          )}
        </div>
      </form>
    </section>
  );
}

BookForm.propTypes = {
  onSimpan: PropTypes.func.isRequired,
  bukuDiedit: PropTypes.shape({
    id: PropTypes.number.isRequired,
    judul: PropTypes.string.isRequired,
    penulis: PropTypes.string.isRequired,
    status: PropTypes.oneOf(["milik", "baca", "beli"]).isRequired
  }),
  onBatalEdit: PropTypes.func
};

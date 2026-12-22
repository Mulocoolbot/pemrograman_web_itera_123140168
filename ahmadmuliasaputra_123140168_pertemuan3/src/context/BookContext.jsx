import { createContext, useContext } from "react";
import PropTypes from "prop-types";
import { useLocalStorage } from "../hooks/useLocalStorage";

const KEY_STORAGE_BUKU = "daftar_buku_123140168";

export const LABEL_STATUS = {
  milik: "Sudah Dimiliki",
  baca: "Sedang Dibaca",
  beli: "Ingin Dibeli"
};

const BookContext = createContext(null);

export function BookProvider({ children }) {
  const [daftarBuku, setDaftarBuku] = useLocalStorage(KEY_STORAGE_BUKU, []);

  const tambahBuku = ({ judul, penulis, status }) => {
    setDaftarBuku((sebelumnya) => {
      const idBaru = sebelumnya.reduce((max, item) => (item.id > max ? item.id : max), 0) + 1;
      const bukuBaru = { id: idBaru, judul, penulis, status };
      return [...sebelumnya, bukuBaru];
    });
  };

  const editBuku = (id, dataBaru) => {
    setDaftarBuku((sebelumnya) =>
      sebelumnya.map((item) => (item.id === id ? { ...item, ...dataBaru } : item))
    );
  };

  const hapusBuku = (id) => {
    setDaftarBuku((sebelumnya) => sebelumnya.filter((item) => item.id !== id));
  };

  return (
    <BookContext.Provider value={{ daftarBuku, tambahBuku, editBuku, hapusBuku }}>
      {children}
    </BookContext.Provider>
  );
}

BookProvider.propTypes = {
  children: PropTypes.node.isRequired
};

export function useBooks() {
  const context = useContext(BookContext);
  if (!context) {
    throw new Error("useBooks harus digunakan di dalam BookProvider.");
  }
  return context;
}

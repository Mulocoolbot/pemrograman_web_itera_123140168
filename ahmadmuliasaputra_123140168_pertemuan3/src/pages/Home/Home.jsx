import { useState, useMemo } from "react";
import { useBooks } from "../../context/BookContext";
import { BookForm } from "../../components/BookForm/BookForm";
import { BookFilter } from "../../components/BookFilter/BookFilter";
import { BookList } from "../../components/BookList/BookList";

export function Home() {
  const { daftarBuku, tambahBuku, editBuku, hapusBuku } = useBooks();
  const [bukuDiedit, setBukuDiedit] = useState(null);
  const [statusAktif, setStatusAktif] = useState("semua");
  const [kataKunci, setKataKunci] = useState("");

  const bukuTersaring = useMemo(() => {
    const query = kataKunci.trim().toLowerCase();
    return daftarBuku.filter((buku) => {
      const cocokStatus = statusAktif === "semua" || buku.status === statusAktif;
      const cocokCari =
        !query ||
        buku.judul.toLowerCase().includes(query) ||
        buku.penulis.toLowerCase().includes(query);
      return cocokStatus && cocokCari;
    });
  }, [daftarBuku, statusAktif, kataKunci]);

  const handleSimpan = (dataBuku) => {
    if (bukuDiedit) {
      editBuku(bukuDiedit.id, dataBuku);
      setBukuDiedit(null);
    } else {
      tambahBuku(dataBuku);
    }
  };

  const handleHapus = (id) => {
    hapusBuku(id);
    if (bukuDiedit && bukuDiedit.id === id) {
      setBukuDiedit(null);
    }
  };

  const sedangFilter = statusAktif !== "semua" || kataKunci.trim().length > 0;

  return (
    <main className="layout-grid">
      <div className="panel-kiri">
        <BookForm
          onSimpan={handleSimpan}
          bukuDiedit={bukuDiedit}
          onBatalEdit={() => setBukuDiedit(null)}
        />
      </div>

      <div className="panel-kanan">
        <section className="card" aria-labelledby="judul-koleksi">
          <h2 id="judul-koleksi" className="card-title">
            Daftar Koleksi Buku
          </h2>
          <BookFilter
            statusAktif={statusAktif}
            onUbahStatus={setStatusAktif}
            kataKunci={kataKunci}
            onUbahKataKunci={setKataKunci}
            jumlahTampil={bukuTersaring.length}
            totalBuku={daftarBuku.length}
          />
          <BookList
            daftarBuku={bukuTersaring}
            onEdit={setBukuDiedit}
            onHapus={handleHapus}
            sedangFilter={sedangFilter}
          />
        </section>
      </div>
    </main>
  );
}

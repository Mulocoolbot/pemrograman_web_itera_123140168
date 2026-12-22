"""Model abstract item perpustakaan beserta subclass Book dan Magazine."""

from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """Abstract base class untuk seluruh koleksi perpustakaan."""

    def __init__(self, item_id, judul, tahun_terbit):
        """Menginisialisasi atribut dasar item perpustakaan."""
        self._item_id = item_id
        self._judul = judul
        self._tahun_terbit = tahun_terbit
        self.__dipinjam = False

    @property
    def item_id(self):
        """Mengembalikan ID unik item."""
        return self._item_id

    @property
    def judul(self):
        """Mengembalikan judul item."""
        return self._judul

    @property
    def tahun_terbit(self):
        """Mengembalikan tahun terbit item."""
        return self._tahun_terbit

    @property
    def is_dipinjam(self):
        """Mengembalikan status apakah item sedang dipinjam."""
        return self.__dipinjam

    def pinjam(self):
        """Menandai item sebagai sedang dipinjam."""
        if self.__dipinjam:
            return False
        self.__dipinjam = True
        return True

    def kembalikan(self):
        """Menandai item sebagai tersedia kembali."""
        if not self.__dipinjam:
            return False
        self.__dipinjam = False
        return True

    @abstractmethod
    def get_detail(self):
        """Mengembalikan ringkasan detail item."""

    @abstractmethod
    def hitung_denda(self, hari_terlambat):
        """Menghitung nominal denda keterlambatan dalam rupiah."""


class Book(LibraryItem):
    """Koleksi buku dengan denda keterlambatan Rp 2.000 per hari."""

    TARIF_DENDA_HARIAN = 2000

    def __init__(self, item_id, judul, tahun_terbit, penulis, jumlah_halaman):
        """Menginisialisasi data buku."""
        super().__init__(item_id, judul, tahun_terbit)
        self._penulis = penulis
        self._jumlah_halaman = jumlah_halaman

    def get_detail(self):
        """Mengembalikan detail buku dalam satu baris teks."""
        status = "Dipinjam" if self.is_dipinjam else "Tersedia"
        return (
            f"[Buku] {self._item_id} | {self._judul} ({self._tahun_terbit}) | "
            f"Penulis: {self._penulis}, {self._jumlah_halaman} hal | Status: {status}"
        )

    def hitung_denda(self, hari_terlambat):
        """Menghitung denda buku (Rp 2.000/hari)."""
        hari = max(0, hari_terlambat)
        return hari * self.TARIF_DENDA_HARIAN


class Magazine(LibraryItem):
    """Koleksi majalah dengan denda keterlambatan Rp 1.000 per hari."""

    TARIF_DENDA_HARIAN = 1000

    def __init__(self, item_id, judul, tahun_terbit, edisi, penerbit):
        """Menginisialisasi data majalah."""
        super().__init__(item_id, judul, tahun_terbit)
        self._edisi = edisi
        self._penerbit = penerbit

    def get_detail(self):
        """Mengembalikan detail majalah dalam satu baris teks."""
        status = "Dipinjam" if self.is_dipinjam else "Tersedia"
        return (
            f"[Majalah] {self._item_id} | {self._judul} ({self._tahun_terbit}) | "
            f"Edisi: {self._edisi}, Penerbit: {self._penerbit} | Status: {status}"
        )

    def hitung_denda(self, hari_terlambat):
        """Menghitung denda majalah (Rp 1.000/hari)."""
        hari = max(0, hari_terlambat)
        return hari * self.TARIF_DENDA_HARIAN

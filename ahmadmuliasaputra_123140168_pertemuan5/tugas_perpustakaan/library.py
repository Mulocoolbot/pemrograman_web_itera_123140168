"""Class pengelola koleksi perpustakaan."""

from library_item import LibraryItem


class Library:
    """Mengelola penambahan, pencarian, peminjaman, dan pengembalian item."""

    def __init__(self, nama):
        """Menginisialisasi nama perpustakaan dan koleksi private."""
        self.__nama = nama
        self.__koleksi = []

    @property
    def nama(self):
        """Mengembalikan nama perpustakaan."""
        return self.__nama

    def tambah_item(self, item):
        """Menambahkan objek LibraryItem ke koleksi bila ID belum terdaftar."""
        if not isinstance(item, LibraryItem):
            raise TypeError("Item harus merupakan turunan LibraryItem.")

        for koleksi_item in self.__koleksi:
            if koleksi_item.item_id.lower() == item.item_id.lower():
                raise ValueError(f"ID item '{item.item_id}' sudah terdaftar.")

        self.__koleksi.append(item)

    def tampilkan_tersedia(self):
        """Menampilkan dan mengembalikan daftar item yang sedang tersedia."""
        tersedia = [item for item in self.__koleksi if not item.is_dipinjam]
        print(f"\n=== Katalog Tersedia - {self.__nama} ===")
        if not tersedia:
            print("Belum ada item yang tersedia saat ini.")
            return tersedia

        for nomor, item in enumerate(tersedia, start=1):
            print(f"{nomor}. {item.get_detail()}")
        print(f"Total item tersedia: {len(tersedia)}")
        return tersedia

    def cari_item(self, kata_kunci):
        """Mencari item berdasarkan kecocokan judul atau ID (case-insensitive)."""
        query = kata_kunci.strip().lower()
        if not query:
            return []

        return [
            item
            for item in self.__koleksi
            if query in item.judul.lower() or query == item.item_id.lower()
        ]

    def _ambil_item_by_id(self, item_id):
        """Mencari satu item berdasarkan ID secara persis."""
        target = item_id.strip().lower()
        for item in self.__koleksi:
            if item.item_id.lower() == target:
                return item
        return None

    def pinjam_item(self, item_id, member=None):
        """Memproses peminjaman item berdasarkan ID."""
        item = self._ambil_item_by_id(item_id)
        if item is None:
            return False, f"Item dengan ID '{item_id}' tidak ditemukan."
        if not item.pinjam():
            return False, f"Item '{item.judul}' sedang dipinjam."

        if member is not None:
            member.pinjam_item(item.item_id)
        return True, f"Berhasil meminjam '{item.judul}' ({item.item_id})."

    def kembalikan_item(self, item_id, hari_terlambat=0, member=None):
        """Memproses pengembalian item dan menghitung denda keterlambatan."""
        item = self._ambil_item_by_id(item_id)
        if item is None:
            return False, f"Item dengan ID '{item_id}' tidak ditemukan.", 0
        if not item.kembalikan():
            return False, f"Item '{item.judul}' tidak sedang dipinjam.", 0

        if member is not None:
            member.kembalikan_item(item.item_id)
        denda = item.hitung_denda(hari_terlambat)
        return True, f"Berhasil mengembalikan '{item.judul}' ({item.item_id}).", denda

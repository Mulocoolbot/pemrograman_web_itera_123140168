"""Model anggota perpustakaan dengan prinsip encapsulation."""


class Member:
    """Representasi anggota perpustakaan."""

    def __init__(self, member_id, nama):
        """Menginisialisasi ID anggota, nama, dan daftar pinjaman private."""
        self.__member_id = member_id
        self.__nama = nama.strip()
        self.__daftar_pinjaman = []

    @property
    def member_id(self):
        """Mengembalikan ID anggota."""
        return self.__member_id

    @property
    def nama(self):
        """Mengembalikan nama anggota."""
        return self.__nama

    @nama.setter
    def nama(self, nama_baru):
        """Mengubah nama anggota dengan validasi tidak kosong."""
        bersih = nama_baru.strip()
        if not bersih:
            raise ValueError("Nama anggota tidak boleh kosong.")
        self.__nama = bersih

    @property
    def daftar_pinjaman(self):
        """Mengembalikan salinan daftar ID item yang sedang dipinjam."""
        return list(self.__daftar_pinjaman)

    def pinjam_item(self, item_id):
        """Mencatat ID item ke daftar pinjaman anggota."""
        if item_id not in self.__daftar_pinjaman:
            self.__daftar_pinjaman.append(item_id)

    def kembalikan_item(self, item_id):
        """Menghapus ID item dari daftar pinjaman anggota."""
        if item_id in self.__daftar_pinjaman:
            self.__daftar_pinjaman.remove(item_id)

    def get_info(self):
        """Mengembalikan ringkasan profil dan jumlah pinjaman anggota."""
        return (
            f"{self.__nama} ({self.__member_id}) - "
            f"Pinjaman aktif: {len(self.__daftar_pinjaman)} item"
        )

"""Latihan 1b: Perbandingan gaya prosedural dan OOP."""


def buat_buku_prosedural(judul, penulis, stok):
    """Membuat data buku dalam bentuk dictionary."""
    return {"judul": judul, "penulis": penulis, "stok": stok}


def pinjam_prosedural(buku):
    """Mengurangi stok buku secara prosedural."""
    if buku["stok"] > 0:
        buku["stok"] -= 1
        return f"Berhasil meminjam '{buku['judul']}'. Sisa stok: {buku['stok']}"
    return f"Stok '{buku['judul']}' habis."


class Buku:
    """Representasi buku dengan pendekatan OOP."""

    def __init__(self, judul, penulis, stok):
        """Menginisialisasi atribut buku."""
        self.judul = judul
        self.penulis = penulis
        self.stok = stok

    def pinjam(self):
        """Mengurangi stok buku melalui method objek."""
        if self.stok > 0:
            self.stok -= 1
            return f"Berhasil meminjam '{self.judul}'. Sisa stok: {self.stok}"
        return f"Stok '{self.judul}' habis."


def main():
    """Membandingkan hasil pendekatan prosedural dan OOP."""
    print("--- Prosedural ---")
    buku_dict = buat_buku_prosedural("Clean Code", "Robert C. Martin", 2)
    print(pinjam_prosedural(buku_dict))

    print("\n--- OOP ---")
    buku_obj = Buku("Clean Code", "Robert C. Martin", 2)
    print(buku_obj.pinjam())


if __name__ == "__main__":
    main()

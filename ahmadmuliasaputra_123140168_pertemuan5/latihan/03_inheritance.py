"""Latihan 3: Inheritance (pewarisan) dengan super()."""


class Kendaraan:
    """Class induk kendaraan."""

    def __init__(self, merek, tahun):
        """Menginisialisasi merek dan tahun kendaraan."""
        self.merek = merek
        self.tahun = tahun

    def info(self):
        """Mengembalikan informasi dasar kendaraan."""
        return f"{self.merek} ({self.tahun})"


class Mobil(Kendaraan):
    """Subclass kendaraan untuk mobil."""

    def __init__(self, merek, tahun, jumlah_pintu):
        """Menginisialisasi atribut mobil dengan memanggil super()."""
        super().__init__(merek, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info(self):
        """Mengembalikan informasi lengkap mobil."""
        return f"Mobil {super().info()} - {self.jumlah_pintu} pintu"


class Motor(Kendaraan):
    """Subclass kendaraan untuk motor."""

    def __init__(self, merek, tahun, jenis):
        """Menginisialisasi atribut motor dengan memanggil super()."""
        super().__init__(merek, tahun)
        self.jenis = jenis

    def info(self):
        """Mengembalikan informasi lengkap motor."""
        return f"Motor {super().info()} - jenis {self.jenis}"


def main():
    """Menampilkan contoh objek Mobil dan Motor."""
    daftar_kendaraan = [
        Mobil("Toyota Avanza", 2022, 4),
        Motor("Honda Vario", 2023, "Skutik"),
    ]
    for kendaraan in daftar_kendaraan:
        print(kendaraan.info())


if __name__ == "__main__":
    main()

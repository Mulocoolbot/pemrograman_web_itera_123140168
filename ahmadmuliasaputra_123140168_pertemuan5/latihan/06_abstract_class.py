"""Latihan 6: Abstract class dengan modul abc."""

from abc import ABC, abstractmethod


class BangunDatar(ABC):
    """Abstract base class untuk bangun datar."""

    @abstractmethod
    def luas(self):
        """Menghitung luas bangun datar."""

    @abstractmethod
    def keliling(self):
        """Menghitung keliling bangun datar."""


class Persegi(BangunDatar):
    """Implementasi bangun datar persegi."""

    def __init__(self, sisi):
        """Menginisialisasi sisi persegi."""
        self.sisi = sisi

    def luas(self):
        """Mengembalikan luas persegi."""
        return self.sisi * self.sisi

    def keliling(self):
        """Mengembalikan keliling persegi."""
        return 4 * self.sisi


class Lingkaran(BangunDatar):
    """Implementasi bangun datar lingkaran."""

    PI = 3.14159

    def __init__(self, jari_jari):
        """Menginisialisasi jari-jari lingkaran."""
        self.jari_jari = jari_jari

    def luas(self):
        """Mengembalikan luas lingkaran."""
        return self.PI * self.jari_jari * self.jari_jari

    def keliling(self):
        """Mengembalikan keliling lingkaran."""
        return 2 * self.PI * self.jari_jari


def main():
    """Menguji instansiasi abstract class dan implementasi subclass."""
    try:
        BangunDatar()
    except TypeError as err:
        print("Abstract class tidak bisa diinstansiasi langsung:", err)

    daftar_bangun = [Persegi(5), Lingkaran(7)]
    for bangun in daftar_bangun:
        print(
            f"{type(bangun).__name__:<10} -> "
            f"luas={bangun.luas():.2f}, keliling={bangun.keliling():.2f}"
        )


if __name__ == "__main__":
    main()

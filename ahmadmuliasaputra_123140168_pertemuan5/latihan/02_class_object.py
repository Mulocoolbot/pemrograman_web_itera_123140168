"""Latihan 2: Pembuatan class dan object di Python."""


class Mahasiswa:
    """Model sederhana data mahasiswa."""

    kampus = "Institut Teknologi Sumatera"

    def __init__(self, nama, nim, ipk):
        """Menginisialisasi atribut instance mahasiswa."""
        self.nama = nama
        self.nim = nim
        self.ipk = ipk

    def tampilkan_profil(self):
        """Mengembalikan ringkasan profil mahasiswa."""
        return f"{self.nama} ({self.nim}) - IPK: {self.ipk:.2f} | {self.kampus}"

    def status_akademik(self):
        """Menentukan status akademik sederhana berdasarkan IPK."""
        if self.ipk >= 3.5:
            return "Pujian"
        if self.ipk >= 2.75:
            return "Sangat Memuaskan"
        return "Perlu Peningkatan"


def main():
    """Membuat dua objek Mahasiswa dan memanggil method-nya."""
    mhs1 = Mahasiswa("Ahmad Mulia Saputra", "123140168", 3.62)
    mhs2 = Mahasiswa("Raka Pratama", "123140112", 3.15)

    for mhs in (mhs1, mhs2):
        print(mhs.tampilkan_profil())
        print("Status:", mhs.status_akademik())


if __name__ == "__main__":
    main()

"""Latihan 4: Encapsulation dengan atribut protected, private, dan @property."""


class RekeningBank:
    """Representasi rekening bank sederhana dengan validasi saldo."""

    def __init__(self, pemilik, saldo_awal=0):
        """Menginisialisasi pemilik (protected) dan saldo (private)."""
        self._pemilik = pemilik
        self.__saldo = max(0, saldo_awal)

    @property
    def saldo(self):
        """Mengembalikan nilai saldo secara read-only."""
        return self.__saldo

    def setor(self, jumlah):
        """Menambahkan saldo apabila nominal positif."""
        if jumlah <= 0:
            raise ValueError("Nominal setoran harus lebih dari 0.")
        self.__saldo += jumlah

    def tarik(self, jumlah):
        """Mengurangi saldo apabila nominal valid dan mencukupi."""
        if jumlah <= 0:
            raise ValueError("Nominal penarikan harus lebih dari 0.")
        if jumlah > self.__saldo:
            raise ValueError("Saldo tidak mencukupi.")
        self.__saldo -= jumlah


def main():
    """Mendemonstrasikan akses aman ke saldo melalui property dan method."""
    rekening = RekeningBank("Ahmad", 150000)
    print(f"Pemilik    : {rekening._pemilik}")
    print(f"Saldo awal : Rp {rekening.saldo:,}".replace(",", "."))

    rekening.setor(50000)
    rekening.tarik(30000)
    print(f"Saldo akhir: Rp {rekening.saldo:,}".replace(",", "."))


if __name__ == "__main__":
    main()

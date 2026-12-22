"""Latihan 1a: Pembuktian bahwa segala sesuatu di Python adalah objek."""


def sapa(nama):
    """Mengembalikan pesan sapaan sederhana."""
    return f"Halo, {nama}"


def main():
    """Menampilkan tipe, status object, dan id dari berbagai data Python."""
    angka = 42
    teks = "Praktikum PAW"
    daftar = [1, 2, 3]

    sampel = [
        ("angka", angka),
        ("teks", teks),
        ("daftar", daftar),
        ("fungsi", sapa),
    ]

    for label, nilai in sampel:
        print(
            f"{label:<7}: tipe={type(nilai).__name__:<8} "
            f"| isinstance(object)={isinstance(nilai, object)} | id={id(nilai)}"
        )

    print("Method string upper():", teks.upper())
    print("Pemanggilan fungsi   :", sapa("Ahmad"))


if __name__ == "__main__":
    main()

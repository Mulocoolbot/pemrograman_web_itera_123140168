"""Program utama untuk menguji modul math_operations dengan 2 cara impor."""

import math_operations
from math_operations import (
    celsius_ke_fahrenheit,
    celsius_ke_kelvin,
    keliling_persegi_panjang,
    luas_persegi_panjang,
)


def main():
    """Menguji seluruh fungsi bangun datar dan konversi suhu."""
    sisi = 6
    panjang = 10
    lebar = 4
    jari_jari = 7
    suhu_c = 28

    print("=== Pengujian Modul math_operations ===")
    print(f"Konstanta PI: {math_operations.PI}")

    print("\n--- Persegi (import math_operations) ---")
    print(f"Sisi     : {sisi}")
    print(f"Luas     : {math_operations.luas_persegi(sisi):.2f}")
    print(f"Keliling : {math_operations.keliling_persegi(sisi):.2f}")

    print("\n--- Persegi Panjang (from math_operations import ...) ---")
    print(f"Panjang  : {panjang}, Lebar: {lebar}")
    print(f"Luas     : {luas_persegi_panjang(panjang, lebar):.2f}")
    print(f"Keliling : {keliling_persegi_panjang(panjang, lebar):.2f}")

    print("\n--- Lingkaran (import math_operations) ---")
    print(f"Jari-jari: {jari_jari}")
    print(f"Luas     : {math_operations.luas_lingkaran(jari_jari):.2f}")
    print(f"Keliling : {math_operations.keliling_lingkaran(jari_jari):.2f}")

    print("\n--- Konversi Suhu (from math_operations import ...) ---")
    print(f"Suhu awal : {suhu_c:.2f} C")
    print(f"Fahrenheit: {celsius_ke_fahrenheit(suhu_c):.2f} F")
    print(f"Kelvin    : {celsius_ke_kelvin(suhu_c):.2f} K")


if __name__ == "__main__":
    main()

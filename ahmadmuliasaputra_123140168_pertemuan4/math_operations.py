"""Modul operasi matematika bangun datar dan konversi suhu."""

PI = 3.14159


def luas_persegi(sisi):
    """Menghitung luas persegi berdasarkan panjang sisi."""
    return sisi * sisi


def keliling_persegi(sisi):
    """Menghitung keliling persegi berdasarkan panjang sisi."""
    return 4 * sisi


def luas_persegi_panjang(panjang, lebar):
    """Menghitung luas persegi panjang dari panjang dan lebar."""
    return panjang * lebar


def keliling_persegi_panjang(panjang, lebar):
    """Menghitung keliling persegi panjang dari panjang dan lebar."""
    return 2 * (panjang + lebar)


def luas_lingkaran(jari_jari):
    """Menghitung luas lingkaran menggunakan konstanta PI."""
    return PI * jari_jari * jari_jari


def keliling_lingkaran(jari_jari):
    """Menghitung keliling lingkaran menggunakan konstanta PI."""
    return 2 * PI * jari_jari


def celsius_ke_fahrenheit(celsius):
    """Mengonversi suhu dari derajat Celsius ke Fahrenheit."""
    return (celsius * 9 / 5) + 32


def celsius_ke_kelvin(celsius):
    """Mengonversi suhu dari derajat Celsius ke Kelvin."""
    return celsius + 273.15

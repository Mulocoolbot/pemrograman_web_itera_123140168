"""Program penghitung Body Mass Index (BMI) dan kategorinya."""


def minta_angka_positif(pesan):
    """Meminta input angka positif (> 0) dari pengguna secara berulang."""
    while True:
        nilai_str = input(pesan).strip()
        try:
            nilai = float(nilai_str)
            if nilai <= 0:
                print("Input harus lebih besar dari 0. Silakan coba lagi.")
                continue
            return nilai
        except ValueError:
            print("Input harus berupa angka yang valid. Silakan coba lagi.")


def hitung_bmi(berat_kg, tinggi_m):
    """Menghitung nilai BMI dari berat badan (kg) dan tinggi badan (m)."""
    return berat_kg / (tinggi_m * tinggi_m)


def tentukan_kategori_bmi(bmi):
    """Menentukan kategori BMI berdasarkan standar rentang nilai."""
    if bmi < 18.5:
        return "Berat badan kurang"
    elif bmi < 25:
        return "Berat badan normal"
    elif bmi < 30:
        return "Berat badan berlebih"
    else:
        return "Obesitas"


def main():
    """Menjalankan alur utama program penghitung BMI."""
    print("=== Program Penghitung BMI ===")
    berat = minta_angka_positif("Masukkan berat badan (kg): ")
    tinggi = minta_angka_positif("Masukkan tinggi badan (m): ")

    bmi = hitung_bmi(berat, tinggi)
    kategori = tentukan_kategori_bmi(bmi)

    print("\n--- Hasil Perhitungan ---")
    print(f"Berat badan : {berat:.2f} kg")
    print(f"Tinggi badan: {tinggi:.2f} m")
    print(f"Nilai BMI   : {bmi:.2f}")
    print(f"Kategori    : {kategori}")


if __name__ == "__main__":
    main()

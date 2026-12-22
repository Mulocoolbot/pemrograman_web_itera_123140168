"""Program pengelolaan dan penilaian data mahasiswa."""

DATA_MAHASISWA = [
    {
        "nama": "Ahmad Mulia Saputra",
        "nim": "123140168",
        "nilai_uts": 86,
        "nilai_uas": 90,
        "nilai_tugas": 88,
    },
    {
        "nama": "Raka Pratama",
        "nim": "123140112",
        "nilai_uts": 74,
        "nilai_uas": 78,
        "nilai_tugas": 80,
    },
    {
        "nama": "Siti Nurhaliza",
        "nim": "123140125",
        "nilai_uts": 62,
        "nilai_uas": 65,
        "nilai_tugas": 68,
    },
    {
        "nama": "Bima Wijaya",
        "nim": "123140139",
        "nilai_uts": 52,
        "nilai_uas": 50,
        "nilai_tugas": 58,
    },
    {
        "nama": "Dina Kartika",
        "nim": "123140147",
        "nilai_uts": 40,
        "nilai_uas": 45,
        "nilai_tugas": 48,
    },
    {
        "nama": "Fajar Nugroho",
        "nim": "123140154",
        "nilai_uts": 80,
        "nilai_uas": 76,
        "nilai_tugas": 85,
    },
]


def hitung_nilai_akhir(nilai_uts, nilai_uas, nilai_tugas):
    """Menghitung nilai akhir dengan bobot UTS 30%, UAS 40%, dan Tugas 30%."""
    return (0.30 * nilai_uts) + (0.40 * nilai_uas) + (0.30 * nilai_tugas)


def tentukan_grade(nilai_akhir):
    """Menentukan grade huruf dari nilai akhir mahasiswa."""
    if nilai_akhir >= 80:
        return "A"
    elif nilai_akhir >= 70:
        return "B"
    elif nilai_akhir >= 60:
        return "C"
    elif nilai_akhir >= 50:
        return "D"
    else:
        return "E"


def olah_data_nilai(data_mahasiswa):
    """Menambahkan nilai akhir dan grade untuk setiap data mahasiswa."""
    hasil = []
    for mhs in data_mahasiswa:
        nilai_akhir = hitung_nilai_akhir(
            mhs["nilai_uts"],
            mhs["nilai_uas"],
            mhs["nilai_tugas"],
        )
        hasil.append(
            {
                "nama": mhs["nama"],
                "nim": mhs["nim"],
                "nilai_akhir": nilai_akhir,
                "grade": tentukan_grade(nilai_akhir),
            }
        )
    return hasil


def tampilkan_tabel(daftar_hasil):
    """Mencetak tabel ringkasan nilai mahasiswa secara rapi di terminal."""
    garis = "+" + "-" * 4 + "+" + "-" * 23 + "+" + "-" * 13 + "+" + "-" * 13 + "+" + "-" * 7 + "+"
    print(garis)
    print(f"| {'No':^2} | {'Nama':<21} | {'NIM':<11} | {'Nilai Akhir':>11} | {'Grade':^5} |")
    print(garis)
    for indeks, mhs in enumerate(daftar_hasil, start=1):
        print(
            f"| {indeks:^2} | {mhs['nama']:<21} | {mhs['nim']:<11} "
            f"| {mhs['nilai_akhir']:>11.2f} | {mhs['grade']:^5} |"
        )
    print(garis)


def cari_nilai_ekstrem(daftar_hasil):
    """Mengembalikan pasangan mahasiswa nilai tertinggi dan terendah."""
    tertinggi = max(daftar_hasil, key=lambda item: item["nilai_akhir"])
    terendah = min(daftar_hasil, key=lambda item: item["nilai_akhir"])
    return tertinggi, terendah


def main():
    """Menjalankan alur utama program penilaian mahasiswa."""
    daftar_hasil = olah_data_nilai(DATA_MAHASISWA)

    print("=== Daftar Nilai Mahasiswa ===")
    tampilkan_tabel(daftar_hasil)

    tertinggi, terendah = cari_nilai_ekstrem(daftar_hasil)
    print("\n--- Ringkasan Nilai ---")
    print(
        f"Nilai Tertinggi: {tertinggi['nama']} ({tertinggi['nim']}) "
        f"- {tertinggi['nilai_akhir']:.2f} (Grade {tertinggi['grade']})"
    )
    print(
        f"Nilai Terendah : {terendah['nama']} ({terendah['nim']}) "
        f"- {terendah['nilai_akhir']:.2f} (Grade {terendah['grade']})"
    )


if __name__ == "__main__":
    main()

"""Menu CLI sederhana Sistem Manajemen Perpustakaan OOP."""

from library import Library
from library_item import Book, Magazine
from member import Member


def buat_perpustakaan_awal():
    """Membuat instance perpustakaan dengan data awal buku dan majalah."""
    perpustakaan = Library("Perpustakaan Teknik Informatika ITERA")
    data_awal = [
        Book("B001", "Clean Code", 2008, "Robert C. Martin", 464),
        Book("B002", "Pemrograman Python Modern", 2023, "Budi Raharjo", 320),
        Book("B003", "Basis Data Relasional", 2022, "Fathansyah", 412),
        Magazine("M001", "National Geographic Indonesia", 2025, "Vol. 21 No. 3", "Gramedia"),
        Magazine("M002", "InfoKomputer", 2024, "Edisi Oktober", "Kompas Gramedia"),
    ]
    for item in data_awal:
        perpustakaan.tambah_item(item)

    anggota = Member("ANG01", "Ahmad Mulia Saputra")
    return perpustakaan, anggota


def baca_angka(pesan):
    """Membaca input bilangan bulat non-negatif."""
    while True:
        try:
            angka = int(input(pesan).strip())
            if angka < 0:
                print("Angka tidak boleh negatif.")
                continue
            return angka
        except ValueError:
            print("Masukkan angka bulat yang valid.")


def tampilkan_menu():
    """Mencetak daftar menu utama aplikasi CLI."""
    print("\n--- Menu Perpustakaan ---")
    print("1. Tampilkan Katalog Tersedia")
    print("2. Tambah Buku Baru")
    print("3. Tambah Majalah Baru")
    print("4. Cari Item (Judul / ID)")
    print("5. Pinjam Item")
    print("6. Kembalikan Item & Hitung Denda")
    print("0. Keluar")


def handle_tambah_buku(perpustakaan):
    """Meminta input pengguna lalu menambahkan buku baru ke perpustakaan."""
    print("\n--- Tambah Buku Baru ---")
    item_id = input("ID Buku       : ").strip()
    judul = input("Judul Buku    : ").strip()
    tahun = baca_angka("Tahun Terbit  : ")
    penulis = input("Penulis       : ").strip()
    halaman = baca_angka("Jumlah Halaman: ")

    if not item_id or not judul or not penulis:
        print("ID, judul, dan penulis wajib diisi.")
        return

    try:
        buku = Book(item_id, judul, tahun, penulis, halaman)
        perpustakaan.tambah_item(buku)
        print(f"Buku '{judul}' ({item_id}) berhasil ditambahkan.")
    except ValueError as err:
        print(f"Gagal menambahkan: {err}")


def handle_tambah_majalah(perpustakaan):
    """Meminta input pengguna lalu menambahkan majalah baru ke perpustakaan."""
    print("\n--- Tambah Majalah Baru ---")
    item_id = input("ID Majalah  : ").strip()
    judul = input("Judul       : ").strip()
    tahun = baca_angka("Tahun Terbit: ")
    edisi = input("Edisi       : ").strip()
    penerbit = input("Penerbit    : ").strip()

    if not item_id or not judul or not edisi or not penerbit:
        print("Seluruh data majalah wajib diisi.")
        return

    try:
        majalah = Magazine(item_id, judul, tahun, edisi, penerbit)
        perpustakaan.tambah_item(majalah)
        print(f"Majalah '{judul}' ({item_id}) berhasil ditambahkan.")
    except ValueError as err:
        print(f"Gagal menambahkan: {err}")


def handle_cari_item(perpustakaan):
    """Mencari item berdasarkan judul atau ID dan mencetak hasilnya."""
    kata_kunci = input("\nMasukkan kata kunci judul atau ID: ").strip()
    hasil = perpustakaan.cari_item(kata_kunci)
    if not hasil:
        print(f"Item dengan kata kunci '{kata_kunci}' tidak ditemukan.")
        return

    print(f"Ditemukan {len(hasil)} item:")
    for nomor, item in enumerate(hasil, start=1):
        print(f"{nomor}. {item.get_detail()}")


def main():
    """Menjalankan loop menu CLI sistem perpustakaan."""
    perpustakaan, anggota = buat_perpustakaan_awal()
    print(f"Selamat datang di {perpustakaan.nama}")
    print(f"Anggota aktif: {anggota.get_info()}")

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            perpustakaan.tampilkan_tersedia()
        elif pilihan == "2":
            handle_tambah_buku(perpustakaan)
        elif pilihan == "3":
            handle_tambah_majalah(perpustakaan)
        elif pilihan == "4":
            handle_cari_item(perpustakaan)
        elif pilihan == "5":
            item_id = input("Masukkan ID item yang dipinjam: ").strip()
            _, pesan = perpustakaan.pinjam_item(item_id, anggota)
            print(pesan)
        elif pilihan == "6":
            item_id = input("Masukkan ID item yang dikembalikan: ").strip()
            hari = baca_angka("Jumlah hari terlambat (0 jika tepat waktu): ")
            berhasil, pesan, denda = perpustakaan.kembalikan_item(item_id, hari, anggota)
            print(pesan)
            if berhasil:
                print(f"Total denda: Rp {denda:,}".replace(",", "."))
        elif pilihan == "0":
            print("Terima kasih telah menggunakan sistem perpustakaan.")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 6.")


if __name__ == "__main__":
    main()

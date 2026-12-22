# Tugas Praktikum PAW Pertemuan 5 - Python OOP

## Identitas

- **Nama:** Ahmad Mulia Saputra
- **NIM:** 123140168
- **Kelas:** RB
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web (PAW) ITERA 2026/2027

## Deskripsi

Folder ini berisi 7 file latihan konsep dasar Object-Oriented Programming (OOP) Python di direktori `latihan/` serta implementasi **Sistem Manajemen Perpustakaan Sederhana** berbasis CLI pada direktori `tugas_perpustakaan/`.

## Penerapan 4 Pilar OOP (`tugas_perpustakaan/`)

1. **Abstraction**
   - `LibraryItem(ABC)` pada `library_item.py` mendefinisikan abstract base class dengan dua abstract method: `get_detail()` dan `hitung_denda(hari_terlambat)`.
   - Kelas `LibraryItem` tidak dapat diinstansiasi langsung dan mewajibkan setiap subclass mengimplementasikan kedua method tersebut.

2. **Encapsulation**
   - `LibraryItem` menggunakan atribut protected (`_item_id`, `_judul`, `_tahun_terbit`), atribut private (`__dipinjam`), serta `@property` (`item_id`, `judul`, `tahun_terbit`, `is_dipinjam`). Status peminjaman hanya dapat diubah lewat method `pinjam()` dan `kembalikan()`.
   - `Member` pada `member.py` membungkus `__member_id`, `__nama` (dengan validasi setter), dan `__daftar_pinjaman` (property mengembalikan salinan list).
   - `Library` pada `library.py` menyimpan daftar item secara private pada `self.__koleksi` dan membatasi perubahan melalui method `tambah_item()`, `pinjam_item()`, dan `kembalikan_item()`.

3. **Inheritance**
   - `Book` dan `Magazine` mewarisi `LibraryItem` dan memanggil `super().__init__()` untuk menginisialisasi atribut umum sebelum menambahkan atribut khusus masing-masing (`_penulis`/`_jumlah_halaman` untuk buku, `_edisi`/`_penerbit` untuk majalah).

4. **Polymorphism**
   - `Book` dan `Magazine` mengimplementasikan `get_detail()` dan `hitung_denda(hari_terlambat)` secara berbeda (denda buku Rp 2.000/hari, denda majalah Rp 1.000/hari).
   - Class `Library` dapat menampilkan dan menghitung denda seluruh item secara seragam tanpa perlu memeriksa tipe subclass satu per satu.

## Struktur Direktori

```text
ahmadmuliasaputra_123140168_pertemuan5/
├── .gitignore
├── README.md
├── latihan/
│   ├── 01_everything_is_object.py
│   ├── 01_procedural_vs_oop.py
│   ├── 02_class_object.py
│   ├── 03_inheritance.py
│   ├── 04_encapsulation.py
│   ├── 05_polymorphism.py
│   └── 06_abstract_class.py
├── tugas_perpustakaan/
│   ├── library_item.py
│   ├── member.py
│   ├── library.py
│   └── main.py
└── screenshots/
    ├── 01_katalog_perpustakaan.png
    └── 02_tambah_dan_cari.png
```

## Cara Menjalankan

Masuk ke folder pertemuan:

```bash
cd ahmadmuliasaputra_123140168_pertemuan5
```

1. **Menjalankan aplikasi CLI Perpustakaan:**
   ```bash
   python3 tugas_perpustakaan/main.py
   ```
   (atau `python tugas_perpustakaan/main.py` pada lingkungan yang memetakan `python` ke Python 3).

2. **Menjalankan file latihan OOP:**
   ```bash
   python3 latihan/01_everything_is_object.py
   python3 latihan/01_procedural_vs_oop.py
   python3 latihan/02_class_object.py
   python3 latihan/03_inheritance.py
   python3 latihan/04_encapsulation.py
   python3 latihan/05_polymorphism.py
   python3 latihan/06_abstract_class.py
   ```

## Screenshot Output Terminal

### 1. Menampilkan Katalog Perpustakaan Tersedia
![Katalog Perpustakaan Tersedia](screenshots/01_katalog_perpustakaan.png)

### 2. Menambah Buku Baru dan Mencari Item (Judul & ID)
![Tambah Buku Baru dan Pencarian Item](screenshots/02_tambah_dan_cari.png)

# Tugas Praktikum PAW Pertemuan 1 - JavaScript Dasar

## Identitas

- **Nama:** Ahmad Mulia Saputra
- **NIM:** 123140168
- **Kelas:** RB
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web (PAW) ITERA 2026/2027

## Deskripsi Aplikasi

Aplikasi **Kasir & Keranjang Belanja Sederhana (Mini POS)** berbasis Vanilla HTML, CSS, dan JavaScript. Aplikasi ini membantu mencatat barang belanjaan, memvalidasi input, menghitung subtotal, diskon otomatis atau kode promo, kembalian secara realtime, serta menyimpan isi keranjang ke `localStorage` agar data tetap tersimpan saat halaman dimuat ulang.

Selain aplikasi utama, folder `modul/` berisi latihan singkat materi dasar JavaScript (`let`/`const`, kondisional, perulangan `for`, method array `map`/`filter`/`reduce`, dan manipulasi DOM sederhana).

## Struktur Folder

```text
ahmadmuliasaputra_123140168_pertemuan1/
├── index.html
├── style.css
├── script.js
├── README.md
├── modul/
│   ├── latihan_dasar.html
│   └── latihan_dasar.js
└── screenshots/
    ├── .gitkeep
    ├── 01_form_utama.png
    ├── 02_validasi_error.png
    └── 03_keranjang_kalkulator.png
```

## Cara Menjalankan

1. **Membuka langsung di browser:** klik dua kali file `index.html` atau buka melalui menu Open File di browser.
2. **Menggunakan Live Server (VS Code):** klik kanan pada `index.html`, lalu pilih **Open with Live Server**.
3. Untuk melihat latihan dasar JS, klik tautan **Lihat Latihan Dasar JS** di kanan atas halaman utama atau buka file `modul/latihan_dasar.html`.

## Checklist Fitur

- [x] Validasi form input barang (`Nama Barang` minimal 3 karakter, `Harga Satuan` angka minimal `500`, `Qty` angka bulat minimal `1`).
- [x] Pesan error teks merah tepat di bawah input yang salah dan reset form otomatis setelah input valid ditambahkan.
- [x] Perhitungan subtotal per baris (`Harga Satuan * Qty`) dan total belanja otomatis.
- [x] Diskon otomatis 10% untuk total belanja >= Rp 50.000 atau menggunakan kode promo `HEMAT10`.
- [x] Format mata uang Rupiah menggunakan `Intl.NumberFormat('id-ID')`.
- [x] Input `Uang Bayar` dengan perhitungan kembalian realtime dan status peringatan jika uang belum mencukupi.
- [x] Tabel keranjang dengan kolom `No`, `Nama Barang`, `Harga Satuan`, `Qty`, `Subtotal`, dan tombol `Hapus` di tiap baris.
- [x] Penyimpanan dan pemuatan ulang keranjang menggunakan `localStorage` (`JSON.stringify()` dan `JSON.parse()`).
- [x] Tombol `Transaksi Baru / Reset` untuk mengosongkan keranjang dan menghapus data di `localStorage`.
- [x] File latihan dasar JavaScript pada folder `modul/`.

## Penjelasan Teknis Singkat

### 1. Validasi Form
Event `submit` pada `#form-barang` ditangani fungsi `tambahBarang()` dengan `event.preventDefault()`. Nilai input diperiksa oleh `validasiInput()` untuk memastikan nama tidak kurang dari 3 karakter, harga berupa angka minimal `500`, dan qty berupa bilangan bulat minimal `1`. Jika salah satu aturan tidak terpenuhi, kelas `.input-error` dan pesan merah ditampilkan di elemen `<small class="error-text">` tepat di bawah input terkait, dan barang tidak dimasukkan ke array `daftarBarang`.

### 2. Kalkulator & Perhitungan Otomatis
Setiap perubahan keranjang, kode promo, atau uang bayar akan memanggil `hitungRingkasan()`. Total belanja dihitung dengan `Array.prototype.reduce()`. Diskon 10% aktif apabila total belanja minimal `Rp 50.000` atau kode promo `HEMAT10` dimasukkan. Seluruh nominal diformat memakai `Intl.NumberFormat('id-ID')`. Kembalian dihitung realtime lewat `hitungKembalian()` dengan membandingkan input `Uang Bayar` terhadap `Total Akhir`.

### 3. Penyimpanan `localStorage`
Data keranjang disimpan di key `kasir_keranjang_123140168` menggunakan `JSON.stringify(daftarBarang)` setiap kali barang ditambah atau dihapus. Saat halaman dibuka kembali, `muatDariStorage()` membaca dan memvalidasi hasil `JSON.parse()`. Tombol `Transaksi Baru / Reset` mengosongkan array sekaligus memanggil `localStorage.removeItem()`.

## Screenshot

### 1. Form Utama dan Keranjang (Kondisi Awal)
![Tampilan Awal Form Utama](screenshots/01_form_utama.png)

### 2. Tampilan Error Validasi Input
![Tampilan Error Validasi Input](screenshots/02_validasi_error.png)

### 3. Keranjang Terisi, Diskon Otomatis, dan Perhitungan Kembalian
![Tampilan Keranjang Belanja, Diskon, dan Kembalian](screenshots/03_keranjang_kalkulator.png)

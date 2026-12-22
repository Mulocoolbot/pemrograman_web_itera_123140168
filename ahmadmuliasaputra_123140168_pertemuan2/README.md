# Tugas Praktikum PAW Pertemuan 2 - JavaScript Next Gen (ES6+)

## Identitas

- **Nama:** Ahmad Mulia Saputra
- **NIM:** 123140168
- **Kelas:** RB
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web (PAW) ITERA 2026/2027

## Deskripsi Aplikasi

Aplikasi **Personal Dashboard Mahasiswa** berbasis HTML, CSS, dan JavaScript ES6+ yang menggabungkan pengelolaan daftar tugas/jadwal kuliah dengan informasi cuaca sekitar kampus ITERA dan kutipan harian dari API publik tanpa API key.

### Fitur Utama
- **Manajemen Tugas (CRUD):** tambah tugas baru (judul, mata kuliah/kategori, deadline), edit tugas yang ada, tandai selesai/batal selesai, dan hapus tugas.
- **Validasi Form:** menampilkan pesan error teks merah di bawah input apabila judul kurang dari 3 karakter, mata kuliah kurang dari 2 karakter, atau deadline belum dipilih.
- **Ringkasan Statistik:** menghitung otomatis jumlah total tugas, tugas belum selesai, dan tugas selesai.
- **Penyimpanan Lokal:** data tugas disimpan persisten di `localStorage` dengan key `dashboard_mahasiswa_123140168`.
- **Widget Cuaca ITERA (Open-Meteo):** menampilkan suhu, kondisi cuaca, kecepatan angin, dan waktu pembaruan untuk koordinat `-5.36, 105.31` lengkap dengan tombol muat ulang dan tampilan fallback saat offline/gagal fetch.
- **Widget Kutipan Harian (DummyJSON):** menampilkan kutipan acak dan penulisnya lengkap dengan tombol kutipan baru dan kutipan cadangan saat offline/gagal fetch.

## Struktur Folder

```text
ahmadmuliasaputra_123140168_pertemuan2/
├── index.html
├── style.css
├── app.js
├── README.md
└── screenshots/
    └── 01_dashboard.png
```

## Cara Menjalankan

1. **Membuka langsung di browser:** buka file `index.html` di browser modern (Chrome/Edge/Firefox).
2. **Menggunakan Live Server (VS Code):** klik kanan `index.html`, lalu pilih **Open with Live Server**.
3. **Menggunakan server lokal terminal (opsional):**
   ```bash
   python3 -m http.server 8000
   ```
   lalu akses `http://localhost:8000/ahmadmuliasaputra_123140168_pertemuan2/`.

## Screenshot

![Tampilan Personal Dashboard Mahasiswa](screenshots/01_dashboard.png)

## Daftar Fitur ES6+ yang Digunakan

Seluruh fitur berikut telah dicek langsung pada file final `app.js` (tidak menggunakan `var` di seluruh kode).

| Fitur ES6+ | Nama File | Nomor Baris | Keterangan Implementasi |
| --- | --- | --- | --- |
| `let` dan `const` | `app.js` | `1-4`, `154`, `176-178`, `364` | Konstanta konfigurasi (`KEY_STORAGE`, `URL_CUACA_ITERA`, `URL_KUTIPAN`), variabel `let valid`, serta deklarasi variabel lokal dan instance `app` tanpa `var`. |
| Arrow Functions | `app.js` | `6-12`, `14-25`, `27-36`, `94-97`, `99-114` | Tiga arrow function utilitas (`escapeHtml`, `formatTanggal`, `deskripsiCuaca`) dan callback event listener/array method. |
| Template Literals | `app.js` | `252-256`, `261-265`, `277-295`, `311`, `317-327`, `344`, `349-352` | Rendering dinamis statistik, empty state, daftar tugas, pesan error HTTP, widget cuaca, dan kutipan harian. |
| Classes (`TaskItem` & `DashboardApp`) | `app.js` | `38-50`, `52-362` | `TaskItem` sebagai model data tugas (dengan method `toggleSelesai()`) dan `DashboardApp` sebagai pengelola state, `localStorage`, DOM, serta fetch API. |
| Destructuring | `app.js` | `18`, `39`, `104`, `208`, `271`, `314-315`, `347` | Array destructuring tanggal `[tahun, bulan, hari]` serta object destructuring pada parameter constructor, `tombol.dataset`, objek tugas, dan respons JSON API. |
| Spread Operator (Immutable State) | `app.js` | `48`, `187`, `194` | Membuat salinan instance `TaskItem` baru saat toggle selesai/edit (`{ ...this }`, `{ ...item }`) dan menambahkan tugas baru secara immutable (`[...this.daftarTugas, tugasBaru]`). |
| Modern Array Methods (`map`, `filter`, `reduce`, `find`) | `app.js` | `18`, `127`, `185`, `192`, `203`, `231`, `239`, `249`, `270` | Konversi data storage, update/render daftar dengan `map`, hapus dan hitung tugas selesai dengan `filter`, generate ID baru dengan `reduce`, serta cari tugas edit dengan `find`. |
| `async/await` + `try/catch` | `app.js` | `305-336`, `338-361` | Fetch API asinkron ke Open-Meteo (`fetchCuaca`) dan DummyJSON (`fetchKutipan`) beserta penanganan fallback offline di blok `catch`. |

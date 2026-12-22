# Tugas Praktikum PAW Pertemuan 3 - React Basics

## Identitas

- **Nama:** Ahmad Mulia Saputra
- **NIM:** 123140168
- **Kelas:** RB
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web (PAW) ITERA 2026/2027

## Deskripsi Aplikasi

Aplikasi **Manajemen Buku Pribadi** yang dibangun menggunakan React (JavaScript `.jsx`/`.js`) dan Vite. Aplikasi ini memungkinkan pengguna mengelola koleksi buku pribadi beserta status membacanya (`Sudah Dimiliki`, `Sedang Dibaca`, dan `Ingin Dibeli`), melakukan pencarian dan filter status, menyimpan data secara otomatis di `localStorage`, serta melihat ringkasan statistik koleksi pada halaman `/stats`.

### Fitur Utama
- **Tambah, Edit, dan Hapus Buku:** formulir terpadu untuk menambah buku baru (`judul`, `penulis`, `status`) atau memperbarui buku yang dipilih.
- **Validasi Form Input:** menampilkan pesan error teks merah di bawah input apabila judul atau nama penulis kosong.
- **Filter Status & Pencarian:** filter berdasarkan status (`Semua`, `Sudah Dimiliki`, `Sedang Dibaca`, `Ingin Dibeli`) dan pencarian real-time berdasarkan judul atau penulis.
- **Halaman Statistik (`/stats`):** menampilkan total buku, jumlah tiap status, jumlah penulis unik, dan distribusi persentase koleksi menggunakan React Router dan custom hook `useBookStats`.
- **Persistensi Data:** seluruh perubahan data tersimpan otomatis di `localStorage` melalui custom hook `useLocalStorage`.

## Struktur Folder

```text
ahmadmuliasaputra_123140168_pertemuan3/
├── index.html
├── package.json
├── vite.config.js
├── README.md
├── screenshots/
│   ├── 01_halaman_utama.png
│   ├── 02_halaman_stats.png
│   └── 03_hasil_testing.png
└── src/
    ├── App.jsx
    ├── App.test.jsx
    ├── index.css
    ├── main.jsx
    ├── setupTests.js
    ├── components/
    │   ├── BookFilter/BookFilter.jsx
    │   ├── BookForm/BookForm.jsx
    │   └── BookList/BookList.jsx
    ├── context/
    │   └── BookContext.jsx
    ├── hooks/
    │   ├── useBookStats.js
    │   ├── useBookStats.test.js
    │   └── useLocalStorage.js
    └── pages/
        ├── Home/Home.jsx
        └── Stats/Stats.jsx
```

## Cara Instalasi & Menjalankan

Masuk ke folder pertemuan:

```bash
cd ahmadmuliasaputra_123140168_pertemuan3
```

1. **Pasang dependensi:**
   ```bash
   npm install
   ```
2. **Jalankan development server:**
   ```bash
   npm run dev
   ```
3. **Jalankan unit test:**
   ```bash
   npm test
   ```
4. **Build untuk produksi:**
   ```bash
   npm run build
   ```

## Penjelasan Fitur React

- **Functional Components & Hooks:** seluruh tampilan ditulis sebagai functional component menggunakan `useState`, `useEffect`, dan `useMemo`.
- **Context API (`src/context/BookContext.jsx`):** `BookProvider` dan hook `useBooks()` menyediakan state `daftarBuku` beserta fungsi `tambahBuku`, `editBuku`, dan `hapusBuku` ke halaman `Home` dan `Stats` tanpa prop drilling.
- **Custom Hooks:**
  - `src/hooks/useLocalStorage.js` menyinkronkan state React dengan `localStorage` (`JSON.stringify` / `JSON.parse`).
  - `src/hooks/useBookStats.js` menghitung total buku, jumlah per status, persentase distribusi, dan jumlah penulis unik secara ter-memoize.
- **React Router (`react-router-dom`):** navigasi SPA antara halaman utama (`/`) dan halaman statistik (`/stats`) menggunakan `NavLink`, `Routes`, dan `Route`.
- **PropTypes:** seluruh komponen reusable (`BookForm`, `BookFilter`, `BookList`) dan `BookProvider` memvalidasi tipe props menggunakan `prop-types`.
- **Unit Testing (Vitest + React Testing Library):** terdapat 8 unit test pada `src/hooks/useBookStats.test.js` (2 test) dan `src/App.test.jsx` (6 test) yang menguji perhitungan statistik, validasi form, tambah/edit/hapus buku, filter & pencarian, serta navigasi `/stats`.

## Screenshot

### 1. Halaman Utama (Form, Filter, dan Daftar Buku)
![Halaman Utama Manajemen Buku](screenshots/01_halaman_utama.png)

### 2. Halaman Statistik (`/stats`)
![Halaman Statistik Buku](screenshots/02_halaman_stats.png)

### 3. Hasil Pengujian Unit Test (`npm test`)
![Hasil Pengujian Unit Test Vitest](screenshots/03_hasil_testing.png)

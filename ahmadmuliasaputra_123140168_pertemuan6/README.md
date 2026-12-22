# Tugas Praktikum PAW Pertemuan 6 - Pyramid Framework

## Identitas

- **Nama:** Ahmad Mulia Saputra
- **NIM:** 123140168
- **Kelas:** RB
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web (PAW) ITERA 2026/2027

## Deskripsi API

REST API berbasis **Pyramid Framework**, **SQLAlchemy**, dan **Alembic** untuk mengelola data **Mahasiswa** (`/api/mahasiswa`) dan **Matakuliah** (`/api/matakuliah`).

### Catatan Konfigurasi Database
Pada mesin pengujian lokal, layanan **PostgreSQL** belum terpasang dan Docker daemon sedang tidak aktif. Oleh karena itu:
- `development.ini` menggunakan **SQLite** (`sqlite:///%(here)s/pyramid_mahasiswa.sqlite`) sebagai default agar migrasi Alembic, seeding, server `pserve`, dan seluruh uji `curl` dapat berjalan langsung tanpa hambatan.
- Koneksi **PostgreSQL** (`postgresql://postgres:password@localhost:5432/paw_pertemuan6`) sudah disiapkan sebagai baris komentar di `development.ini` dan sebagai konfigurasi placeholder di `production.ini`. Jika PostgreSQL lokal sudah aktif, cukup pasang extra `pip install -e ".[postgres]"` dan aktifkan baris `sqlalchemy.url` PostgreSQL tersebut.

## Daftar Endpoint

| Method | Endpoint | Keterangan | Status Sukses / Error |
| --- | --- | --- | --- |
| `GET` | `/` | Informasi ringkas API dan daftar endpoint | `200` |
| `GET` | `/api/mahasiswa` | Mengambil semua data mahasiswa | `200` |
| `GET` | `/api/mahasiswa/{id}` | Mengambil detail mahasiswa berdasarkan ID | `200`, `400`, `404` |
| `POST` | `/api/mahasiswa` | Menambah mahasiswa baru (`nim`, `nama`, `jurusan` wajib) | `201`, `400`, `409` |
| `PUT` | `/api/mahasiswa/{id}` | Memperbarui data mahasiswa | `200`, `400`, `404`, `409` |
| `DELETE` | `/api/mahasiswa/{id}` | Menghapus data mahasiswa | `200`, `400`, `404` |
| `GET` | `/api/matakuliah` | Mengambil semua data mata kuliah | `200` |
| `GET` | `/api/matakuliah/{id}` | Mengambil detail mata kuliah berdasarkan ID | `200`, `400`, `404` |
| `POST` | `/api/matakuliah` | Menambah mata kuliah baru (`kode_mk`, `nama_mk`, `sks > 0`, `semester > 0`) | `201`, `400`, `409` |
| `PUT` | `/api/matakuliah/{id}` | Memperbarui data mata kuliah | `200`, `400`, `404`, `409` |
| `DELETE` | `/api/matakuliah/{id}` | Menghapus data mata kuliah | `200`, `400`, `404` |

## Struktur Direktori

```text
ahmadmuliasaputra_123140168_pertemuan6/
├── .gitignore
├── README.md
├── development.ini
├── production.ini
├── setup.py
├── pyramid_mahasiswa/
│   ├── __init__.py
│   ├── routes.py
│   ├── alembic/
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── versions/
│   │       ├── 20261222_30800dfd4120.py
│   │       └── 20261222_07da36b543f1.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── meta.py
│   │   ├── mahasiswa.py
│   │   └── matakuliah.py
│   ├── scripts/
│   │   ├── __init__.py
│   │   └── initialize_db.py
│   └── views/
│       ├── __init__.py
│       ├── default.py
│       ├── mahasiswa.py
│       └── matakuliah.py
└── screenshots/
    ├── 01_curl_mahasiswa.png
    ├── 02_curl_matakuliah_get_post.png
    └── 03_curl_matakuliah_put_delete.png
```

## Cara Instalasi, Migrasi, Seeding, dan Menjalankan

Masuk ke folder pertemuan:

```bash
cd ahmadmuliasaputra_123140168_pertemuan6
```

1. **Buat dan aktifkan virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. **Pasang dependensi (editable mode):**
   ```bash
   pip install --upgrade pip "setuptools<81"
   pip install -e .
   ```
   *(Catatan: `setuptools<81` diperlukan pada Python 3.14 karena Pyramid masih menggunakan `pkg_resources`.)*
3. **Jalankan migrasi Alembic:**
   ```bash
   alembic -c development.ini upgrade head
   ```
4. **Jalankan seeding awal (idempoten, aman dijalankan berulang):**
   ```bash
   initialize_pyramid_mahasiswa_db development.ini
   ```
5. **Jalankan server development:**
   ```bash
   pserve development.ini
   ```
   Server berjalan di `http://127.0.0.1:6543`.

## Contoh Pengujian dengan `curl`

```bash
# Ambil semua data
curl -i http://127.0.0.1:6543/api/mahasiswa
curl -i http://127.0.0.1:6543/api/matakuliah

# Tambah mata kuliah baru (201 Created)
curl -i -X POST http://127.0.0.1:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk":"IF3105","nama_mk":"Keamanan Informasi","sks":3,"semester":5}'

# Update mata kuliah (200 OK)
curl -i -X PUT http://127.0.0.1:6543/api/matakuliah/4 \
  -H "Content-Type: application/json" \
  -d '{"nama_mk":"Keamanan Jaringan dan Informasi","sks":4}'

# Hapus mata kuliah (200 OK)
curl -i -X DELETE http://127.0.0.1:6543/api/matakuliah/4
```

## Screenshot Pengujian `curl`

### 1. CRUD `/api/mahasiswa`
![Uji cURL CRUD Mahasiswa](screenshots/01_curl_mahasiswa.png)

### 2. `GET` & `POST /api/matakuliah` (termasuk Validasi `400` dan `404`)
![Uji cURL GET dan POST Matakuliah](screenshots/02_curl_matakuliah_get_post.png)

### 3. `PUT` & `DELETE /api/matakuliah`
![Uji cURL PUT dan DELETE Matakuliah](screenshots/03_curl_matakuliah_put_delete.png)

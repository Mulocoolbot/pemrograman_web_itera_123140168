# Tugas Praktikum PAW Pertemuan 7 - Basis Data (SQLAlchemy, Alembic & Pyramid)

## Identitas

- **Nama:** Ahmad Mulia Saputra
- **NIM:** 123140168
- **Kelas:** RB
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web (PAW) ITERA 2026/2027

## Deskripsi & Arsitektur Berlapis

REST API berbasis **Pyramid Framework**, **SQLAlchemy**, **Alembic**, **Marshmallow**, dan **Pytest** yang mengelola 2 entitas berelasi (`Category` dan `Product`) dengan arsitektur berlapis:

- **`app/models/`** — definisi tabel SQLAlchemy (`categories` dan `products`), constraint (`price > 0`, `stock >= 0`), serta relasi dua arah.
- **`app/schemas/`** — validasi input dan serialisasi output menggunakan **Marshmallow** (mengembalikan HTTP `400` dengan detail error per field jika tidak valid).
- **`app/services/`** — `category_service.py` dan `product_service.py` memisahkan logika bisnis dan query database dari view.
- **`app/views/`** — handler HTTP untuk `/api/v1/categories` dan `/api/v1/products` beserta pemetaan exception service ke status HTTP (`400`, `404`, `409`).
- **CORS:** header `Access-Control-Allow-Origin`, `Access-Control-Allow-Methods`, dan `Access-Control-Allow-Headers` ditambahkan melalui subscriber `NewResponse` di `app/__init__.py` (preflight `OPTIONS` ditangani dengan status `204`).

### Relasi `Category` -> `Product`
Relasi **one-to-many** (satu kategori memiliki banyak produk):
- `Category.products` menggunakan `relationship("Product", back_populates="category", cascade="all, delete-orphan")`.
- `Product.category_id` menggunakan `ForeignKey("categories.id", ondelete="CASCADE")` dengan `Product.category = relationship("Category", back_populates="products")`.
- Pada SQLite, event listener `PRAGMA foreign_keys=ON` diaktifkan di `app/models/__init__.py` agar constraint foreign key dan cascade berjalan konsisten seperti PostgreSQL.

## Daftar Endpoint

| Method | Endpoint | Keterangan | Status |
| --- | --- | --- | --- |
| `GET` | `/` | Informasi ringkas API v1 | `200` |
| `GET` | `/api/v1/categories` | Daftar semua kategori + `product_count` | `200` |
| `GET` | `/api/v1/categories/{id}` | Detail kategori | `200`, `400`, `404` |
| `POST` | `/api/v1/categories` | Tambah kategori baru (`name` unik min 2 karakter) | `201`, `400`, `409` |
| `PUT` | `/api/v1/categories/{id}` | Perbarui kategori | `200`, `400`, `404`, `409` |
| `DELETE` | `/api/v1/categories/{id}` | Hapus kategori (beserta produk terkait) | `200`, `400`, `404` |
| `GET` | `/api/v1/products` | Daftar produk + objek `category` (filter opsional `?category_id=`) | `200`, `400` |
| `GET` | `/api/v1/products/{id}` | Detail produk beserta kategori | `200`, `400`, `404` |
| `POST` | `/api/v1/products` | Tambah produk (`price > 0`, `stock >= 0`, `category_id` valid) | `201`, `400` |
| `PUT` | `/api/v1/products/{id}` | Perbarui produk | `200`, `400`, `404` |
| `DELETE` | `/api/v1/products/{id}` | Hapus produk | `200`, `400`, `404` |

## Struktur Direktori

```text
ahmadmuliasaputra_123140168_pertemuan7/
├── .env.example
├── .gitignore
├── README.md
├── alembic.ini
├── development.ini
├── setup.py
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 20261222_ae444e86513b.py
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── category.py
│   │   ├── meta.py
│   │   └── product.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── category_schema.py
│   │   └── product_schema.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── category_service.py
│   │   ├── exceptions.py
│   │   └── product_service.py
│   └── views/
│       ├── __init__.py
│       ├── category_views.py
│       ├── default.py
│       └── product_views.py
├── scripts/
│   ├── __init__.py
│   └── seed.py
├── tests/
│   ├── conftest.py
│   └── test_api.py
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.jsx
│       ├── api.js
│       ├── index.css
│       ├── main.jsx
│       ├── components/
│       │   ├── ProductForm.jsx
│       │   └── ProductTable.jsx
│       └── pages/
│           ├── CategoriesPage.jsx
│           └── ProductsPage.jsx
└── screenshots/
    ├── 01_alembic_pytest.png
    ├── 02_curl_api_v1.png
    └── 03_bonus_frontend.png
```

## Setup `.env` dan Database

Salin `.env.example` menjadi `.env` (file `.env` sudah masuk `.gitignore`):

```bash
cp .env.example .env
```

- **PostgreSQL:** jika layanan PostgreSQL lokal sudah aktif, isi `DATABASE_URL` pada `.env` (mis. `postgresql://postgres:password@localhost:5432/paw_pertemuan7`) dan pasang extra driver dengan `pip install -e ".[postgres,dev]"`.
- **Fallback lokal SQLite:** pada mesin pengujian ini PostgreSQL belum terpasang dan Docker daemon tidak aktif, sehingga `development.ini` dan `alembic.ini` memakai `sqlite:///./pertemuan7.sqlite` sebagai default jika `DATABASE_URL` tidak diset.

## Cara Menjalankan

Masuk ke folder pertemuan:

```bash
cd ahmadmuliasaputra_123140168_pertemuan7
```

1. **Buat venv dan pasang dependensi:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install --upgrade pip "setuptools<81"
   pip install -e ".[dev]"
   ```
2. **Jalankan migrasi Alembic:**
   ```bash
   alembic upgrade head
   ```
3. **Jalankan seeding awal (3 kategori dan 5 produk, idempoten):**
   ```bash
   python scripts/seed.py
   ```
4. **Jalankan pengujian unit test (`pytest`):**
   ```bash
   pytest -v
   ```
   Seluruh tes berjalan menggunakan database SQLite temporer terisolasi per tes (`tmp_path` pada `tests/conftest.py`).
5. **Jalankan server development (`pserve`):**
   ```bash
   pserve development.ini
   ```
   Server berjalan di `http://127.0.0.1:6543`.

## Bonus Frontend React (`frontend/`)

Antarmuka web sederhana berbasis **Vite + React (JSX murni) + React Router + Tailwind CSS** yang terhubung ke backend Pyramid di `http://localhost:6543/api/v1` melalui `fetch()`:
- Halaman **Produk (`/`)**: menampilkan daftar produk beserta kategori, filter berdasarkan kategori, formulir tambah/edit produk dengan validasi, serta tombol hapus.
- Halaman **Kategori (`/categories`)**: menampilkan daftar kategori beserta jumlah produk (`product_count`), tambah kategori baru, dan hapus kategori.

Cara menjalankan frontend (pastikan backend `pserve development.ini` aktif di terminal lain):

```bash
cd frontend
npm install
npm run dev
```

Build produksi frontend:

```bash
npm run build
```

## Screenshot Verifikasi

### 1. Migrasi Alembic (`alembic upgrade head`), Seeding, dan `pytest -v`
![Output Alembic Upgrade Head dan Pytest](screenshots/01_alembic_pytest.png)

### 2. Pengujian `curl` CRUD `/api/v1/categories` dan `/api/v1/products` (termasuk Validasi `400` dan CORS)
![Output Uji cURL API v1 Categories dan Products](screenshots/02_curl_api_v1.png)

### 3. Bonus Frontend React (CRUD Produk & Kategori)
![Bonus Frontend React CRUD Produk](screenshots/03_bonus_frontend.png)

# Tugas Praktikum PAW Pertemuan 4 - Python Dasar

## Identitas

- **Nama:** Ahmad Mulia Saputra
- **NIM:** 123140168
- **Kelas:** RB
- **Mata Kuliah:** Praktikum Pengembangan Aplikasi Web (PAW) ITERA 2026/2027

## Deskripsi & Alur Program

### 1. Soal 1 - Penghitung BMI (`tugas1_bmi.py`)
Program meminta input berat badan (kg) dan tinggi badan (m) menggunakan `input()`. Fungsi `minta_angka_positif()` memvalidasi input agar berupa angka lebih besar dari 0 (mengulang permintaan jika input tidak valid). Selanjutnya `hitung_bmi()` menghitung `bmi = berat / (tinggi * tinggi)`, dan `tentukan_kategori_bmi()` menentukan kategori menggunakan `if-elif-else`:
- `< 18.5`: Berat badan kurang
- `18.5 <= bmi < 25`: Berat badan normal
- `25 <= bmi < 30`: Berat badan berlebih
- `>= 30`: Obesitas

Hasil BMI ditampilkan dengan format 2 angka di belakang koma menggunakan f-string.

### 2. Soal 2 - Pengelolaan Data Nilai Mahasiswa (`tugas2_nilai_mahasiswa.py`)
Program menyimpan 6 dictionary data mahasiswa dalam list `DATA_MAHASISWA` dengan key `nama`, `nim`, `nilai_uts`, `nilai_uas`, dan `nilai_tugas`. Nilai akhir dihitung dengan rumus `(0.30 * nilai_uts) + (0.40 * nilai_uas) + (0.30 * nilai_tugas)` dan dikonversi ke grade huruf (`A >= 80`, `B >= 70`, `C >= 60`, `D >= 50`, `E < 50`). Hasilnya dicetak sebagai tabel rapi di terminal beserta mahasiswa dengan nilai tertinggi dan terendah.

### 3. Soal 3 - Modul Operasi Matematika & Konversi Suhu (`math_operations.py` & `main.py`)
- `math_operations.py` mendefinisikan konstanta `PI = 3.14159`, fungsi luas dan keliling untuk persegi, persegi panjang, dan lingkaran, serta 2 fungsi konversi suhu (`celsius_ke_fahrenheit` dan `celsius_ke_kelvin`).
- `main.py` mengimpor modul dengan 2 cara (`import math_operations` dan `from math_operations import ...`) lalu menguji dan mencetak seluruh fungsi secara rapi.

Seluruh fungsi pada keempat file Python dilengkapi docstring dan mengikuti konvensi penamaan PEP 8.

## Struktur Folder

```text
ahmadmuliasaputra_123140168_pertemuan4/
├── .gitignore
├── README.md
├── tugas1_bmi.py
├── tugas2_nilai_mahasiswa.py
├── math_operations.py
├── main.py
└── screenshots/
    ├── 01_soal1_bmi.png
    ├── 02_soal2_nilai.png
    └── 03_soal3_math.png
```

## Cara Menjalankan

Masuk ke folder pertemuan:

```bash
cd ahmadmuliasaputra_123140168_pertemuan4
```

Jalankan masing-masing skrip:

```bash
python3 tugas1_bmi.py
python3 tugas2_nilai_mahasiswa.py
python3 main.py
```

## Screenshot Output Terminal

### 1. Soal 1 - Penghitung BMI (`tugas1_bmi.py`)
![Output Soal 1 - Penghitung BMI](screenshots/01_soal1_bmi.png)

### 2. Soal 2 - Tabel Nilai Mahasiswa (`tugas2_nilai_mahasiswa.py`)
![Output Soal 2 - Tabel Nilai Mahasiswa](screenshots/02_soal2_nilai.png)

### 3. Soal 3 - Modul Operasi Matematika & Konversi Suhu (`main.py`)
![Output Soal 3 - Modul Operasi Matematika dan Konversi Suhu](screenshots/03_soal3_math.png)

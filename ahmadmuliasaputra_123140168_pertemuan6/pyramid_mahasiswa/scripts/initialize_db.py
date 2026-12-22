"""Skrip seeding data awal Mahasiswa dan Matakuliah secara idempoten."""

import argparse
from datetime import date
import sys

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from ..models import Mahasiswa, Matakuliah

SEED_MAHASISWA = [
    {
        "nim": "123140168",
        "nama": "Ahmad Mulia Saputra",
        "jurusan": "Teknik Informatika",
        "tanggal_lahir": date(2005, 5, 12),
        "alamat": "Bandar Lampung",
    },
    {
        "nim": "123140112",
        "nama": "Raka Pratama",
        "jurusan": "Teknik Informatika",
        "tanggal_lahir": date(2005, 8, 21),
        "alamat": "Metro",
    },
    {
        "nim": "123140125",
        "nama": "Siti Nurhaliza",
        "jurusan": "Teknik Informatika",
        "tanggal_lahir": date(2005, 2, 14),
        "alamat": "Lampung Selatan",
    },
]

SEED_MATAKULIAH = [
    {
        "kode_mk": "IF2101",
        "nama_mk": "Pemrograman Web",
        "sks": 3,
        "semester": 4,
    },
    {
        "kode_mk": "IF2102",
        "nama_mk": "Basis Data",
        "sks": 3,
        "semester": 3,
    },
    {
        "kode_mk": "IF2103",
        "nama_mk": "Struktur Data dan Algoritma",
        "sks": 4,
        "semester": 3,
    },
]


def seed_data(dbsession):
    """Menambahkan data contoh bila belum tersedia di database."""
    ditambah_mhs = 0
    for data in SEED_MAHASISWA:
        sudah_ada = dbsession.query(Mahasiswa).filter_by(nim=data["nim"]).first()
        if sudah_ada is None:
            dbsession.add(Mahasiswa(**data))
            ditambah_mhs += 1

    ditambah_mk = 0
    for data in SEED_MATAKULIAH:
        sudah_ada = dbsession.query(Matakuliah).filter_by(kode_mk=data["kode_mk"]).first()
        if sudah_ada is None:
            dbsession.add(Matakuliah(**data))
            ditambah_mk += 1

    return ditambah_mhs, ditambah_mk


def parse_args(argv):
    """Membaca argumen path file konfigurasi INI."""
    parser = argparse.ArgumentParser(description="Seed data awal database pyramid_mahasiswa")
    parser.add_argument("config_uri", help="Path ke file konfigurasi INI (mis. development.ini)")
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    """Menjalankan proses seeding database menggunakan transaksi Pyramid."""
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    try:
        with env["request"].tm:
            dbsession = env["request"].dbsession
            ditambah_mhs, ditambah_mk = seed_data(dbsession)
        print(f"Seeding selesai: +{ditambah_mhs} mahasiswa, +{ditambah_mk} matakuliah.")
    except OperationalError:
        print("Database belum siap. Pastikan migrasi Alembic sudah dijalankan.")
        sys.exit(1)
    finally:
        env["closer"]()

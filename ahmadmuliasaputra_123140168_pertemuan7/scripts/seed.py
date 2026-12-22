"""Skrip seeding idempoten untuk 3 kategori dan 5 produk awal."""

from pyramid.paster import bootstrap
import sys

from app.models import Category, Product

SEED_CATEGORIES = [
    {"name": "Elektronik", "description": "Perangkat penunjang kuliah dan produktivitas."},
    {"name": "Alat Tulis", "description": "Perlengkapan tulis harian mahasiswa."},
    {"name": "Buku Kuliah", "description": "Referensi mata kuliah Teknik Informatika."},
]

SEED_PRODUCTS = [
    {"name": "Keyboard Mekanikal", "price": 385000.0, "stock": 12, "category": "Elektronik"},
    {"name": "Mouse Wireless", "price": 125000.0, "stock": 20, "category": "Elektronik"},
    {"name": "Buku Catatan A5", "price": 18000.0, "stock": 45, "category": "Alat Tulis"},
    {"name": "Pulpen Gel 0.5mm", "price": 6500.0, "stock": 80, "category": "Alat Tulis"},
    {
        "name": "Pemrograman Web dengan Python",
        "price": 115000.0,
        "stock": 15,
        "category": "Buku Kuliah",
    },
]


def seed_database(dbsession):
    """Menambahkan data kategori dan produk bila belum ada."""
    map_kategori = {}
    tambah_kat = 0
    for data in SEED_CATEGORIES:
        kategori = dbsession.query(Category).filter_by(name=data["name"]).first()
        if kategori is None:
            kategori = Category(**data)
            dbsession.add(kategori)
            dbsession.flush()
            tambah_kat += 1
        map_kategori[data["name"]] = kategori

    tambah_prod = 0
    for data in SEED_PRODUCTS:
        kategori = map_kategori[data["category"]]
        produk = (
            dbsession.query(Product)
            .filter_by(name=data["name"], category_id=kategori.id)
            .first()
        )
        if produk is None:
            dbsession.add(
                Product(
                    name=data["name"],
                    price=data["price"],
                    stock=data["stock"],
                    category_id=kategori.id,
                )
            )
            tambah_prod += 1

    return tambah_kat, tambah_prod


def main():
    """Menjalankan proses seeding memakai konfigurasi development.ini."""
    config_uri = sys.argv[1] if len(sys.argv) > 1 else "development.ini"
    env = bootstrap(config_uri)
    try:
        with env["request"].tm:
            tambah_kat, tambah_prod = seed_database(env["request"].dbsession)
        print(f"Seeding selesai: +{tambah_kat} kategori, +{tambah_prod} produk.")
    finally:
        env["closer"]()


if __name__ == "__main__":
    main()

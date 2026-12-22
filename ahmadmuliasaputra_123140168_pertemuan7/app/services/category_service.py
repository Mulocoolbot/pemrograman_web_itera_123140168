"""Service logika bisnis dan query database untuk Category."""

from ..models import Category
from .exceptions import ConflictError, NotFoundError


def list_categories(dbsession):
    """Mengambil seluruh kategori berurutan berdasarkan ID."""
    return dbsession.query(Category).order_by(Category.id.asc()).all()


def get_category(dbsession, category_id):
    """Mengambil satu kategori berdasarkan ID atau lempar NotFoundError."""
    category = dbsession.query(Category).filter_by(id=category_id).first()
    if category is None:
        raise NotFoundError(f"Kategori dengan ID {category_id} tidak ditemukan.")
    return category


def create_category(dbsession, data):
    """Membuat kategori baru dengan pengecekan nama unik."""
    name = data["name"].strip()
    duplikat = dbsession.query(Category).filter_by(name=name).first()
    if duplikat is not None:
        raise ConflictError(f"Kategori '{name}' sudah terdaftar.")

    category = Category(name=name, description=data.get("description"))
    dbsession.add(category)
    dbsession.flush()
    return category


def update_category(dbsession, category_id, data):
    """Memperbarui data kategori berdasarkan ID."""
    category = get_category(dbsession, category_id)

    if "name" in data:
        name_baru = data["name"].strip()
        bentrok = (
            dbsession.query(Category)
            .filter(Category.name == name_baru, Category.id != category.id)
            .first()
        )
        if bentrok is not None:
            raise ConflictError(f"Kategori '{name_baru}' sudah digunakan.")
        category.name = name_baru

    if "description" in data:
        category.description = data["description"]

    dbsession.flush()
    return category


def delete_category(dbsession, category_id):
    """Menghapus kategori berdasarkan ID (produk terkait ikut terhapus cascade)."""
    category = get_category(dbsession, category_id)
    dbsession.delete(category)
    dbsession.flush()

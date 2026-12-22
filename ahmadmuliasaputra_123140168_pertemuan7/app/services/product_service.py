"""Service logika bisnis dan query database untuk Product."""

from sqlalchemy.orm import joinedload

from ..models import Category, Product
from .exceptions import BadRequestError, NotFoundError


def _pastikan_kategori_ada(dbsession, category_id):
    """Memvalidasi keberadaan kategori sebelum menulis data produk."""
    category = dbsession.query(Category).filter_by(id=category_id).first()
    if category is None:
        raise BadRequestError(f"Kategori dengan category_id {category_id} tidak ditemukan.")
    return category


def list_products(dbsession, category_id=None):
    """Mengambil seluruh produk (opsional filter berdasarkan category_id)."""
    query = dbsession.query(Product).options(joinedload(Product.category))
    if category_id is not None:
        query = query.filter(Product.category_id == category_id)
    return query.order_by(Product.id.asc()).all()


def get_product(dbsession, product_id):
    """Mengambil satu produk berdasarkan ID beserta relasi kategori."""
    product = (
        dbsession.query(Product)
        .options(joinedload(Product.category))
        .filter_by(id=product_id)
        .first()
    )
    if product is None:
        raise NotFoundError(f"Produk dengan ID {product_id} tidak ditemukan.")
    return product


def create_product(dbsession, data):
    """Menambahkan produk baru setelah memvalidasi relasi category_id."""
    _pastikan_kategori_ada(dbsession, data["category_id"])

    product = Product(
        name=data["name"].strip(),
        price=data["price"],
        stock=data["stock"],
        category_id=data["category_id"],
    )
    dbsession.add(product)
    dbsession.flush()
    dbsession.refresh(product)
    return product


def update_product(dbsession, product_id, data):
    """Memperbarui data produk berdasarkan ID."""
    product = get_product(dbsession, product_id)

    if "category_id" in data:
        _pastikan_kategori_ada(dbsession, data["category_id"])
        product.category_id = data["category_id"]

    if "name" in data:
        product.name = data["name"].strip()
    if "price" in data:
        product.price = data["price"]
    if "stock" in data:
        product.stock = data["stock"]

    dbsession.flush()
    dbsession.refresh(product)
    return product


def delete_product(dbsession, product_id):
    """Menghapus produk berdasarkan ID."""
    product = get_product(dbsession, product_id)
    dbsession.delete(product)
    dbsession.flush()

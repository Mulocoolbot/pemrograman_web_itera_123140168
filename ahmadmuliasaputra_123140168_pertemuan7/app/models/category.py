"""Model SQLAlchemy untuk entitas Category."""

from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship

from .meta import Base


class Category(Base):
    """Kategori produk (one-to-many ke tabel products)."""

    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120), unique=True, nullable=False)
    description = Column(Text, nullable=True)

    products = relationship(
        "Product",
        back_populates="category",
        cascade="all, delete-orphan",
    )

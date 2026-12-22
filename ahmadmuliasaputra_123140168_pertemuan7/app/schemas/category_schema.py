"""Schema validasi dan serialisasi Marshmallow untuk Category."""

from marshmallow import Schema, fields, validate


class CategorySimpleSchema(Schema):
    """Representasi ringkas kategori saat disematkan pada produk."""

    id = fields.Integer()
    name = fields.String()


class CategoryCreateSchema(Schema):
    """Validasi input pembuatan kategori baru."""

    name = fields.String(required=True, validate=validate.Length(min=2, max=120))
    description = fields.String(allow_none=True, load_default=None)


class CategoryUpdateSchema(Schema):
    """Validasi input pembaruan kategori."""

    name = fields.String(validate=validate.Length(min=2, max=120))
    description = fields.String(allow_none=True)


class CategoryResponseSchema(Schema):
    """Serialisasi output kategori lengkap dengan jumlah produk."""

    id = fields.Integer()
    name = fields.String()
    description = fields.String(allow_none=True)
    product_count = fields.Method("get_product_count")

    def get_product_count(self, obj):
        """Menghitung jumlah produk pada kategori."""
        return len(obj.products) if obj.products is not None else 0

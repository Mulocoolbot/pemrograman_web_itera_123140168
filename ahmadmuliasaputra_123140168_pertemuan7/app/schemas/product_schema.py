"""Schema validasi dan serialisasi Marshmallow untuk Product."""

from marshmallow import Schema, fields, validate

from .category_schema import CategorySimpleSchema


class ProductCreateSchema(Schema):
    """Validasi input pembuatan produk baru."""

    name = fields.String(required=True, validate=validate.Length(min=2, max=150))
    price = fields.Float(
        required=True,
        validate=validate.Range(min=0, min_inclusive=False, error="Harga harus lebih besar dari 0."),
    )
    stock = fields.Integer(
        required=True,
        strict=True,
        validate=validate.Range(min=0, error="Stok tidak boleh negatif."),
    )
    category_id = fields.Integer(
        required=True,
        strict=True,
        validate=validate.Range(min=1, error="category_id harus berupa integer positif."),
    )


class ProductUpdateSchema(Schema):
    """Validasi input pembaruan produk."""

    name = fields.String(validate=validate.Length(min=2, max=150))
    price = fields.Float(
        validate=validate.Range(min=0, min_inclusive=False, error="Harga harus lebih besar dari 0.")
    )
    stock = fields.Integer(
        strict=True,
        validate=validate.Range(min=0, error="Stok tidak boleh negatif."),
    )
    category_id = fields.Integer(
        strict=True,
        validate=validate.Range(min=1, error="category_id harus berupa integer positif."),
    )


class ProductResponseSchema(Schema):
    """Serialisasi output produk beserta data kategori berelasi."""

    id = fields.Integer()
    name = fields.String()
    price = fields.Float()
    stock = fields.Integer()
    category_id = fields.Integer()
    category = fields.Nested(CategorySimpleSchema)

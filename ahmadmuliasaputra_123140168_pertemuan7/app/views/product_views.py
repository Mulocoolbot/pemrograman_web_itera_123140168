"""View REST API untuk endpoint /api/v1/products."""

from marshmallow import ValidationError
from pyramid.view import view_config

from ..schemas import ProductCreateSchema, ProductResponseSchema, ProductUpdateSchema
from ..services import product_service
from ..services.exceptions import BadRequestError, NotFoundError

create_schema = ProductCreateSchema()
update_schema = ProductUpdateSchema()
response_schema = ProductResponseSchema()
response_list_schema = ProductResponseSchema(many=True)


def _baca_json(request):
    """Membaca payload JSON dari body request."""
    try:
        data = request.json_body
        if not isinstance(data, dict):
            return None
        return data
    except ValueError:
        return None


def _ambil_id(request):
    """Mem-parsing parameter id dari path URL."""
    try:
        return int(request.matchdict["id"])
    except (KeyError, ValueError):
        return None


@view_config(route_name="products_list", renderer="json")
def list_products_view(request):
    """Mengembalikan seluruh produk (mendukung query opsional ?category_id=)."""
    category_id_param = request.params.get("category_id")
    category_id = None
    if category_id_param is not None:
        try:
            category_id = int(category_id_param)
        except ValueError:
            request.response.status = 400
            return {"error": "Parameter category_id harus berupa integer."}

    products = product_service.list_products(request.dbsession, category_id=category_id)
    return {"data": response_list_schema.dump(products)}


@view_config(route_name="products_detail", renderer="json")
def get_product_view(request):
    """Mengembalikan detail satu produk berdasarkan ID."""
    product_id = _ambil_id(request)
    if product_id is None:
        request.response.status = 400
        return {"error": "ID produk tidak valid."}

    try:
        product = product_service.get_product(request.dbsession, product_id)
        return {"data": response_schema.dump(product)}
    except NotFoundError as err:
        request.response.status = 404
        return {"error": str(err)}


@view_config(route_name="products_create", renderer="json")
def create_product_view(request):
    """Memvalidasi payload dengan Marshmallow lalu membuat produk baru."""
    payload = _baca_json(request)
    if payload is None:
        request.response.status = 400
        return {"error": "Payload JSON tidak valid."}

    try:
        data_valid = create_schema.load(payload)
        product = product_service.create_product(request.dbsession, data_valid)
        request.response.status = 201
        return {"message": "Produk berhasil dibuat.", "data": response_schema.dump(product)}
    except ValidationError as err:
        request.response.status = 400
        return {"error": "Validasi gagal.", "details": err.messages}
    except BadRequestError as err:
        request.response.status = 400
        return {"error": str(err)}


@view_config(route_name="products_update", renderer="json")
def update_product_view(request):
    """Memperbarui produk berdasarkan ID."""
    product_id = _ambil_id(request)
    if product_id is None:
        request.response.status = 400
        return {"error": "ID produk tidak valid."}

    payload = _baca_json(request)
    if payload is None:
        request.response.status = 400
        return {"error": "Payload JSON tidak valid."}

    try:
        data_valid = update_schema.load(payload)
        product = product_service.update_product(request.dbsession, product_id, data_valid)
        return {"message": "Produk berhasil diperbarui.", "data": response_schema.dump(product)}
    except ValidationError as err:
        request.response.status = 400
        return {"error": "Validasi gagal.", "details": err.messages}
    except NotFoundError as err:
        request.response.status = 404
        return {"error": str(err)}
    except BadRequestError as err:
        request.response.status = 400
        return {"error": str(err)}


@view_config(route_name="products_delete", renderer="json")
def delete_product_view(request):
    """Menghapus produk berdasarkan ID."""
    product_id = _ambil_id(request)
    if product_id is None:
        request.response.status = 400
        return {"error": "ID produk tidak valid."}

    try:
        product_service.delete_product(request.dbsession, product_id)
        return {"message": f"Produk dengan ID {product_id} berhasil dihapus."}
    except NotFoundError as err:
        request.response.status = 404
        return {"error": str(err)}

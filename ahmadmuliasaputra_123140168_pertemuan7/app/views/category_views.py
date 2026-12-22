"""View REST API untuk endpoint /api/v1/categories."""

from marshmallow import ValidationError
from pyramid.view import view_config

from ..schemas import CategoryCreateSchema, CategoryResponseSchema, CategoryUpdateSchema
from ..services import category_service
from ..services.exceptions import ConflictError, NotFoundError

create_schema = CategoryCreateSchema()
update_schema = CategoryUpdateSchema()
response_schema = CategoryResponseSchema()
response_list_schema = CategoryResponseSchema(many=True)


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


@view_config(route_name="categories_list", renderer="json")
def list_categories_view(request):
    """Mengembalikan seluruh kategori."""
    categories = category_service.list_categories(request.dbsession)
    return {"data": response_list_schema.dump(categories)}


@view_config(route_name="categories_detail", renderer="json")
def get_category_view(request):
    """Mengembalikan detail satu kategori berdasarkan ID."""
    category_id = _ambil_id(request)
    if category_id is None:
        request.response.status = 400
        return {"error": "ID kategori tidak valid."}

    try:
        category = category_service.get_category(request.dbsession, category_id)
        return {"data": response_schema.dump(category)}
    except NotFoundError as err:
        request.response.status = 404
        return {"error": str(err)}


@view_config(route_name="categories_create", renderer="json")
def create_category_view(request):
    """Memvalidasi payload dengan Marshmallow lalu membuat kategori baru."""
    payload = _baca_json(request)
    if payload is None:
        request.response.status = 400
        return {"error": "Payload JSON tidak valid."}

    try:
        data_valid = create_schema.load(payload)
        category = category_service.create_category(request.dbsession, data_valid)
        request.response.status = 201
        return {"message": "Kategori berhasil dibuat.", "data": response_schema.dump(category)}
    except ValidationError as err:
        request.response.status = 400
        return {"error": "Validasi gagal.", "details": err.messages}
    except ConflictError as err:
        request.response.status = 409
        return {"error": str(err)}


@view_config(route_name="categories_update", renderer="json")
def update_category_view(request):
    """Memperbarui kategori berdasarkan ID."""
    category_id = _ambil_id(request)
    if category_id is None:
        request.response.status = 400
        return {"error": "ID kategori tidak valid."}

    payload = _baca_json(request)
    if payload is None:
        request.response.status = 400
        return {"error": "Payload JSON tidak valid."}

    try:
        data_valid = update_schema.load(payload)
        category = category_service.update_category(request.dbsession, category_id, data_valid)
        return {"message": "Kategori berhasil diperbarui.", "data": response_schema.dump(category)}
    except ValidationError as err:
        request.response.status = 400
        return {"error": "Validasi gagal.", "details": err.messages}
    except NotFoundError as err:
        request.response.status = 404
        return {"error": str(err)}
    except ConflictError as err:
        request.response.status = 409
        return {"error": str(err)}


@view_config(route_name="categories_delete", renderer="json")
def delete_category_view(request):
    """Menghapus kategori berdasarkan ID."""
    category_id = _ambil_id(request)
    if category_id is None:
        request.response.status = 400
        return {"error": "ID kategori tidak valid."}

    try:
        category_service.delete_category(request.dbsession, category_id)
        return {"message": f"Kategori dengan ID {category_id} berhasil dihapus."}
    except NotFoundError as err:
        request.response.status = 404
        return {"error": str(err)}

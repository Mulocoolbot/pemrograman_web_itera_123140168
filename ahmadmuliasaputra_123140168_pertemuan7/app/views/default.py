"""View dasar dan preflight CORS."""

from pyramid.response import Response
from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home_view(request):
    """Menampilkan informasi ringkas API v1."""
    return {
        "aplikasi": "REST API Toko (Category & Product) - Pyramid v1",
        "author": "Ahmad Mulia Saputra (123140168 - RB)",
        "endpoints": {
            "categories": "/api/v1/categories",
            "products": "/api/v1/products",
        },
    }


@view_config(route_name="cors_preflight")
def cors_preflight_view(request):
    """Menangani request preflight OPTIONS untuk CORS."""
    return Response(status=204)

"""Definisi route REST API v1 untuk Categories dan Products."""


def includeme(config):
    """Mendaftarkan seluruh endpoint dengan request_method."""
    config.add_route("home", "/", request_method="GET")
    config.add_route("cors_preflight", "/api/v1/{path:.*}", request_method="OPTIONS")

    config.add_route("categories_list", "/api/v1/categories", request_method="GET")
    config.add_route("categories_create", "/api/v1/categories", request_method="POST")
    config.add_route("categories_detail", "/api/v1/categories/{id}", request_method="GET")
    config.add_route("categories_update", "/api/v1/categories/{id}", request_method="PUT")
    config.add_route("categories_delete", "/api/v1/categories/{id}", request_method="DELETE")

    config.add_route("products_list", "/api/v1/products", request_method="GET")
    config.add_route("products_create", "/api/v1/products", request_method="POST")
    config.add_route("products_detail", "/api/v1/products/{id}", request_method="GET")
    config.add_route("products_update", "/api/v1/products/{id}", request_method="PUT")
    config.add_route("products_delete", "/api/v1/products/{id}", request_method="DELETE")

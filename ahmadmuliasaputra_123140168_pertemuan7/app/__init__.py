"""Entry point aplikasi Pyramid dengan dukungan .env dan CORS."""

import os
from dotenv import load_dotenv
from pyramid.config import Configurator
from pyramid.events import NewResponse


def _tambahkan_header_cors(event):
    """Menambahkan header CORS sederhana pada setiap respons."""
    allow_origin = os.getenv("CORS_ALLOW_ORIGIN", "*")
    headers = event.response.headers
    headers["Access-Control-Allow-Origin"] = allow_origin
    headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
    headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"


def main(global_config, **settings):
    """Mengonfigurasi dan mengembalikan aplikasi WSGI Pyramid."""
    load_dotenv()

    if settings.get("app.testing") != "true" and os.getenv("DATABASE_URL"):
        settings["sqlalchemy.url"] = os.getenv("DATABASE_URL")

    with Configurator(settings=settings) as config:
        config.add_subscriber(_tambahkan_header_cors, NewResponse)
        config.include(".models")
        config.include(".routes")
        config.scan(".views")
    return config.make_wsgi_app()

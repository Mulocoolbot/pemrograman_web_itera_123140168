"""Fixture pytest untuk pengujian endpoint dengan database terisolasi."""

import pytest
from webtest import TestApp

from app import main as app_main
from app.models import get_engine
from app.models.meta import Base


@pytest.fixture
def client(tmp_path):
    """Membuat instance WSGI TestApp dengan SQLite sementara terisolasi."""
    db_file = tmp_path / "test_pertemuan7.sqlite"
    settings = {
        "sqlalchemy.url": f"sqlite:///{db_file}",
        "app.testing": "true",
        "retry.attempts": "1",
    }
    engine = get_engine(settings)
    Base.metadata.create_all(engine)

    wsgi_app = app_main({}, **settings)
    yield TestApp(wsgi_app)
    engine.dispose()

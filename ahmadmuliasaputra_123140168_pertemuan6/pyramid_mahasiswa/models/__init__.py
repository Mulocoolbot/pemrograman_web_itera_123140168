"""Konfigurasi SQLAlchemy engine, session, dan registrasi model."""

from sqlalchemy import engine_from_config
from sqlalchemy.orm import configure_mappers, sessionmaker
import zope.sqlalchemy

from .mahasiswa import Mahasiswa
from .matakuliah import Matakuliah

configure_mappers()


def get_engine(settings, prefix="sqlalchemy."):
    """Membuat SQLAlchemy engine dari dictionary settings INI."""
    return engine_from_config(settings, prefix)


def get_session_factory(engine):
    """Membuat factory session yang terhubung ke engine."""
    factory = sessionmaker()
    factory.configure(bind=engine)
    return factory


def get_tm_session(session_factory, transaction_manager):
    """Mengembalikan session yang terintegrasi dengan transaction manager."""
    dbsession = session_factory()
    zope.sqlalchemy.register(dbsession, transaction_manager=transaction_manager)
    return dbsession


def includeme(config):
    """Mendaftarkan pyramid_tm, pyramid_retry, dan request.dbsession."""
    settings = config.get_settings()
    settings["tm.manager_hook"] = "pyramid_tm.explicit_manager"

    config.include("pyramid_tm")
    config.include("pyramid_retry")

    session_factory = get_session_factory(get_engine(settings))
    config.registry["dbsession_factory"] = session_factory

    config.add_request_method(
        lambda request: get_tm_session(session_factory, request.tm),
        "dbsession",
        reify=True,
    )

"""Konfigurasi runtime migrasi Alembic untuk pyramid_mahasiswa."""

from logging.config import fileConfig
from alembic import context
from pyramid.paster import get_appsettings

from pyramid_mahasiswa.models import get_engine
from pyramid_mahasiswa.models.meta import Base

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

settings = get_appsettings(config.config_file_name)
sqlalchemy_url = settings.get("sqlalchemy.url", "")
target_metadata = Base.metadata


def run_migrations_offline():
    """Menjalankan migrasi dalam mode offline."""
    context.configure(
        url=sqlalchemy_url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
        render_as_batch=sqlalchemy_url.startswith("sqlite"),
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Menjalankan migrasi dalam mode online menggunakan engine aplikasi."""
    connectable = get_engine(settings)

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
            render_as_batch=sqlalchemy_url.startswith("sqlite"),
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

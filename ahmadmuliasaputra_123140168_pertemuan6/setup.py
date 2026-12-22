from setuptools import find_packages, setup

requires = [
    "pyramid>=2.0.2",
    "plaster_pastedeploy>=1.0.1",
    "waitress>=3.0.0",
    "SQLAlchemy>=2.0.36",
    "alembic>=1.14.0",
    "pyramid_tm>=2.6",
    "pyramid_retry>=2.1.1",
    "transaction>=4.0",
    "zope.sqlalchemy>=3.1",
    "setuptools<81",
]

setup(
    name="pyramid_mahasiswa",
    version="0.1.0",
    description="REST API Mahasiswa dan Matakuliah dengan Pyramid Framework",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=requires,
    extras_require={
        "postgres": ["psycopg2-binary"],
    },
    entry_points={
        "paste.app_factory": [
            "main = pyramid_mahasiswa:main",
        ],
        "console_scripts": [
            "initialize_pyramid_mahasiswa_db = pyramid_mahasiswa.scripts.initialize_db:main",
        ],
    },
)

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
    "marshmallow>=3.20,<4",
    "python-dotenv>=1.0.0",
    "setuptools<81",
]

setup(
    name="pyramid_toko_api",
    version="0.1.0",
    description="REST API berlapis Category dan Product (Pyramid + SQLAlchemy + Marshmallow)",
    packages=find_packages(include=["app", "app.*"]),
    include_package_data=True,
    zip_safe=False,
    install_requires=requires,
    extras_require={
        "postgres": ["psycopg2-binary"],
        "dev": ["pytest>=8.0.0", "WebTest>=3.0.0"],
    },
    entry_points={
        "paste.app_factory": [
            "main = app:main",
        ],
    },
)

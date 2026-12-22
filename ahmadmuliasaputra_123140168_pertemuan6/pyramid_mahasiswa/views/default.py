"""View root API."""

from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home_view(request):
    """Menampilkan ringkasan layanan API dan daftar endpoint."""
    return {
        "aplikasi": "REST API Mahasiswa dan Matakuliah (Pyramid)",
        "author": "Ahmad Mulia Saputra (123140168 - RB)",
        "endpoints": {
            "mahasiswa": "/api/mahasiswa",
            "matakuliah": "/api/matakuliah",
        },
    }

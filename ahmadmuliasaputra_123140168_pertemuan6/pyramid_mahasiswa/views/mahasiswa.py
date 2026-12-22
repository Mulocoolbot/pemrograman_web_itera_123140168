"""View CRUD untuk endpoint /api/mahasiswa."""

from datetime import date
from pyramid.view import view_config
from sqlalchemy.exc import DBAPIError

from ..models import Mahasiswa


def _baca_json(request):
    """Membaca body JSON request secara aman."""
    try:
        data = request.json_body
        if not isinstance(data, dict):
            return None
        return data
    except ValueError:
        return None


def _parse_tanggal(nilai):
    """Mengonversi string tanggal YYYY-MM-DD menjadi objek date."""
    if nilai is None or nilai == "":
        return None
    return date.fromisoformat(str(nilai))


def _ambil_mahasiswa_id(request):
    """Mengambil parameter path id dan memastikan berupa integer valid."""
    try:
        return int(request.matchdict["id"])
    except (KeyError, ValueError):
        return None


@view_config(route_name="mahasiswa_list", renderer="json")
def get_semua_mahasiswa(request):
    """Mengembalikan seluruh data mahasiswa."""
    try:
        daftar = request.dbsession.query(Mahasiswa).order_by(Mahasiswa.id.asc()).all()
        return {"mahasiswa": [item.to_dict() for item in daftar]}
    except DBAPIError:
        request.response.status = 500
        return {"error": "Gagal mengambil data mahasiswa dari database."}


@view_config(route_name="mahasiswa_detail", renderer="json")
def get_detail_mahasiswa(request):
    """Mengembalikan detail satu mahasiswa berdasarkan ID."""
    mhs_id = _ambil_mahasiswa_id(request)
    if mhs_id is None:
        request.response.status = 400
        return {"error": "ID mahasiswa tidak valid."}

    mahasiswa = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if mahasiswa is None:
        request.response.status = 404
        return {"error": "Mahasiswa tidak ditemukan."}

    return {"mahasiswa": mahasiswa.to_dict()}


@view_config(route_name="mahasiswa_create", renderer="json")
def tambah_mahasiswa(request):
    """Menambahkan data mahasiswa baru dengan validasi dasar."""
    data = _baca_json(request)
    if data is None:
        request.response.status = 400
        return {"error": "Payload JSON tidak valid."}

    nim = str(data.get("nim", "")).strip()
    nama = str(data.get("nama", "")).strip()
    jurusan = str(data.get("jurusan", "")).strip()
    if not nim or not nama or not jurusan:
        request.response.status = 400
        return {"error": "Field nim, nama, dan jurusan wajib diisi."}

    duplikat = request.dbsession.query(Mahasiswa).filter_by(nim=nim).first()
    if duplikat is not None:
        request.response.status = 409
        return {"error": f"NIM '{nim}' sudah terdaftar."}

    try:
        tanggal_lahir = _parse_tanggal(data.get("tanggal_lahir"))
    except ValueError:
        request.response.status = 400
        return {"error": "Format tanggal_lahir harus YYYY-MM-DD."}

    mahasiswa = Mahasiswa(
        nim=nim,
        nama=nama,
        jurusan=jurusan,
        tanggal_lahir=tanggal_lahir,
        alamat=data.get("alamat"),
    )
    request.dbsession.add(mahasiswa)
    request.dbsession.flush()

    request.response.status = 201
    return {"message": "Mahasiswa berhasil ditambahkan.", "mahasiswa": mahasiswa.to_dict()}


@view_config(route_name="mahasiswa_update", renderer="json")
def update_mahasiswa(request):
    """Memperbarui data mahasiswa berdasarkan ID."""
    mhs_id = _ambil_mahasiswa_id(request)
    if mhs_id is None:
        request.response.status = 400
        return {"error": "ID mahasiswa tidak valid."}

    mahasiswa = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if mahasiswa is None:
        request.response.status = 404
        return {"error": "Mahasiswa tidak ditemukan."}

    data = _baca_json(request)
    if data is None:
        request.response.status = 400
        return {"error": "Payload JSON tidak valid."}

    if "nim" in data:
        nim_baru = str(data["nim"]).strip()
        if not nim_baru:
            request.response.status = 400
            return {"error": "Field nim tidak boleh kosong."}
        bentrok = (
            request.dbsession.query(Mahasiswa)
            .filter(Mahasiswa.nim == nim_baru, Mahasiswa.id != mahasiswa.id)
            .first()
        )
        if bentrok is not None:
            request.response.status = 409
            return {"error": f"NIM '{nim_baru}' sudah digunakan."}
        mahasiswa.nim = nim_baru

    if "nama" in data:
        nama_baru = str(data["nama"]).strip()
        if not nama_baru:
            request.response.status = 400
            return {"error": "Field nama tidak boleh kosong."}
        mahasiswa.nama = nama_baru

    if "jurusan" in data:
        jurusan_baru = str(data["jurusan"]).strip()
        if not jurusan_baru:
            request.response.status = 400
            return {"error": "Field jurusan tidak boleh kosong."}
        mahasiswa.jurusan = jurusan_baru

    if "tanggal_lahir" in data:
        try:
            mahasiswa.tanggal_lahir = _parse_tanggal(data["tanggal_lahir"])
        except ValueError:
            request.response.status = 400
            return {"error": "Format tanggal_lahir harus YYYY-MM-DD."}

    if "alamat" in data:
        mahasiswa.alamat = data["alamat"]

    request.dbsession.flush()
    return {"message": "Mahasiswa berhasil diperbarui.", "mahasiswa": mahasiswa.to_dict()}


@view_config(route_name="mahasiswa_delete", renderer="json")
def hapus_mahasiswa(request):
    """Menghapus data mahasiswa berdasarkan ID."""
    mhs_id = _ambil_mahasiswa_id(request)
    if mhs_id is None:
        request.response.status = 400
        return {"error": "ID mahasiswa tidak valid."}

    mahasiswa = request.dbsession.query(Mahasiswa).filter_by(id=mhs_id).first()
    if mahasiswa is None:
        request.response.status = 404
        return {"error": "Mahasiswa tidak ditemukan."}

    request.dbsession.delete(mahasiswa)
    return {"message": f"Mahasiswa dengan ID {mhs_id} berhasil dihapus."}

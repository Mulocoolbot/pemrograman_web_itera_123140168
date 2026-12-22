"""View CRUD untuk endpoint /api/matakuliah."""

from pyramid.view import view_config
from sqlalchemy.exc import DBAPIError

from ..models import Matakuliah


def _baca_json(request):
    """Membaca body JSON request secara aman."""
    try:
        data = request.json_body
        if not isinstance(data, dict):
            return None
        return data
    except ValueError:
        return None


def _ambil_id_mk(request):
    """Mengambil parameter path id dan memastikan berupa integer valid."""
    try:
        return int(request.matchdict["id"])
    except (KeyError, ValueError):
        return None


def _validasi_integer_positif(nilai):
    """Memastikan nilai berupa integer (bukan bool) dan lebih besar dari 0."""
    if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai <= 0:
        return False
    return True


@view_config(route_name="matakuliah_list", renderer="json")
def get_semua_matakuliah(request):
    """Mengembalikan seluruh data mata kuliah."""
    try:
        daftar = request.dbsession.query(Matakuliah).order_by(Matakuliah.id.asc()).all()
        return {"matakuliah": [item.to_dict() for item in daftar]}
    except DBAPIError:
        request.response.status = 500
        return {"error": "Gagal mengambil data matakuliah dari database."}


@view_config(route_name="matakuliah_detail", renderer="json")
def get_detail_matakuliah(request):
    """Mengembalikan detail satu mata kuliah berdasarkan ID."""
    mk_id = _ambil_id_mk(request)
    if mk_id is None:
        request.response.status = 400
        return {"error": "ID matakuliah tidak valid."}

    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {"error": "Matakuliah tidak ditemukan."}

    return {"matakuliah": mk.to_dict()}


@view_config(route_name="matakuliah_create", renderer="json")
def tambah_matakuliah(request):
    """Menambahkan data mata kuliah baru dengan validasi field wajib."""
    data = _baca_json(request)
    if data is None:
        request.response.status = 400
        return {"error": "Payload JSON tidak valid."}

    kode_mk = data.get("kode_mk")
    nama_mk = data.get("nama_mk")
    sks = data.get("sks")
    semester = data.get("semester")

    if not isinstance(kode_mk, str) or not kode_mk.strip():
        request.response.status = 400
        return {"error": "Field kode_mk wajib diisi."}
    if not isinstance(nama_mk, str) or not nama_mk.strip():
        request.response.status = 400
        return {"error": "Field nama_mk wajib diisi."}
    if not _validasi_integer_positif(sks):
        request.response.status = 400
        return {"error": "Field sks wajib berupa integer lebih besar dari 0."}
    if not _validasi_integer_positif(semester):
        request.response.status = 400
        return {"error": "Field semester wajib berupa integer lebih besar dari 0."}

    kode_bersih = kode_mk.strip()
    duplikat = request.dbsession.query(Matakuliah).filter_by(kode_mk=kode_bersih).first()
    if duplikat is not None:
        request.response.status = 409
        return {"error": f"kode_mk '{kode_bersih}' sudah terdaftar."}

    mk = Matakuliah(
        kode_mk=kode_bersih,
        nama_mk=nama_mk.strip(),
        sks=sks,
        semester=semester,
    )
    request.dbsession.add(mk)
    request.dbsession.flush()

    request.response.status = 201
    return {"message": "Matakuliah berhasil ditambahkan.", "matakuliah": mk.to_dict()}


@view_config(route_name="matakuliah_update", renderer="json")
def update_matakuliah(request):
    """Memperbarui data mata kuliah berdasarkan ID."""
    mk_id = _ambil_id_mk(request)
    if mk_id is None:
        request.response.status = 400
        return {"error": "ID matakuliah tidak valid."}

    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {"error": "Matakuliah tidak ditemukan."}

    data = _baca_json(request)
    if data is None:
        request.response.status = 400
        return {"error": "Payload JSON tidak valid."}

    if "kode_mk" in data:
        kode_baru = data["kode_mk"]
        if not isinstance(kode_baru, str) or not kode_baru.strip():
            request.response.status = 400
            return {"error": "Field kode_mk tidak boleh kosong."}
        kode_bersih = kode_baru.strip()
        bentrok = (
            request.dbsession.query(Matakuliah)
            .filter(Matakuliah.kode_mk == kode_bersih, Matakuliah.id != mk.id)
            .first()
        )
        if bentrok is not None:
            request.response.status = 409
            return {"error": f"kode_mk '{kode_bersih}' sudah digunakan."}
        mk.kode_mk = kode_bersih

    if "nama_mk" in data:
        nama_baru = data["nama_mk"]
        if not isinstance(nama_baru, str) or not nama_baru.strip():
            request.response.status = 400
            return {"error": "Field nama_mk tidak boleh kosong."}
        mk.nama_mk = nama_baru.strip()

    if "sks" in data:
        if not _validasi_integer_positif(data["sks"]):
            request.response.status = 400
            return {"error": "Field sks wajib berupa integer lebih besar dari 0."}
        mk.sks = data["sks"]

    if "semester" in data:
        if not _validasi_integer_positif(data["semester"]):
            request.response.status = 400
            return {"error": "Field semester wajib berupa integer lebih besar dari 0."}
        mk.semester = data["semester"]

    request.dbsession.flush()
    return {"message": "Matakuliah berhasil diperbarui.", "matakuliah": mk.to_dict()}


@view_config(route_name="matakuliah_delete", renderer="json")
def hapus_matakuliah(request):
    """Menghapus data mata kuliah berdasarkan ID."""
    mk_id = _ambil_id_mk(request)
    if mk_id is None:
        request.response.status = 400
        return {"error": "ID matakuliah tidak valid."}

    mk = request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()
    if mk is None:
        request.response.status = 404
        return {"error": "Matakuliah tidak ditemukan."}

    request.dbsession.delete(mk)
    return {"message": f"Matakuliah dengan ID {mk_id} berhasil dihapus."}

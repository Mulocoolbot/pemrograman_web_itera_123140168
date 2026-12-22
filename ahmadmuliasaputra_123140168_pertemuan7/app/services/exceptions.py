"""Exception khusus layer service untuk pemetaan status HTTP di view."""


class NotFoundError(Exception):
    """Dilempar ketika resource tidak ditemukan di database."""


class ConflictError(Exception):
    """Dilempar ketika terjadi duplikasi data unik."""


class BadRequestError(Exception):
    """Dilempar ketika aturan bisnis/relasi tidak terpenuhi."""

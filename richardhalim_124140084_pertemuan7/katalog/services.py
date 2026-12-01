from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from .models import Buku, Penulis


class TidakAda(Exception):
    pass


class RelasiTidakValid(Exception):
    pass


def daftar(db, model):
    return db.scalars(select(model).order_by(model.id)).all()


def detail(db, model, nomor):
    objek = db.get(model, nomor) if nomor <= 2147483647 else None
    if objek is None:
        raise TidakAda("Data tidak ditemukan.")
    return objek


def simpan(db, model, data, objek=None):
    if model is Buku and "penulis_id" in data:
        if db.get(Penulis, data["penulis_id"]) is None:
            raise RelasiTidakValid("Penulis buku belum terdaftar.")
    if objek is None:
        objek = model()
        db.add(objek)
    for kolom, nilai in data.items():
        setattr(objek, kolom, nilai.strip() if isinstance(nilai, str) else nilai)
    try:
        db.flush()
    except IntegrityError as exc:
        raise RelasiTidakValid("Relasi penulis dan buku tidak valid.") from exc
    return objek


def hapus(db, objek):
    if isinstance(objek, Penulis) and objek.buku:
        raise RelasiTidakValid("Hapus atau pindahkan buku penulis ini dahulu.")
    db.delete(objek)
    try:
        db.flush()
    except IntegrityError as exc:
        raise RelasiTidakValid("Data masih digunakan.") from exc

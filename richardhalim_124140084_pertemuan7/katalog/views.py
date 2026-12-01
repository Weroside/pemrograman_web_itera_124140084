from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPConflict, HTTPNotFound
from pyramid.response import Response

from . import services
from .models import Buku, Penulis
from .schemas import BukuSchema, PenulisSchema


SUMBER = {"penulis": (Penulis, PenulisSchema()), "buku": (Buku, BukuSchema())}


def baca_json(request, schema):
    try:
        data = schema.load(request.json_body, partial=request.method == "PUT")
    except ValidationError as exc:
        raise HTTPBadRequest(json_body={"kesalahan": exc.messages}) from exc
    except ValueError as exc:
        raise HTTPBadRequest(json_body={"kesalahan": "JSON tidak valid."}) from exc
    if not data:
        raise HTTPBadRequest(json_body={"kesalahan": "Isi minimal satu kolom."})
    return data


def katalog(request):
    sumber = request.matched_route.name.split(".")[0]
    model, schema = SUMBER[sumber]
    nomor = request.matchdict.get("id")
    try:
        with request.registry.sessions.begin() as db:
            objek = services.detail(db, model, int(nomor)) if nomor else None
            if request.method == "GET":
                if objek is None:
                    return [schema.keluaran(item) for item in services.daftar(db, model)]
                return schema.keluaran(objek)
            if request.method == "DELETE":
                services.hapus(db, objek)
                return Response(status=204)
            data = baca_json(request, schema)
            hasil = services.simpan(db, model, data, objek)
            request.response.status_int = 201 if objek is None else 200
            return schema.keluaran(hasil)
    except services.TidakAda as exc:
        raise HTTPNotFound(json_body={"kesalahan": str(exc)}) from exc
    except services.RelasiTidakValid as exc:
        raise HTTPConflict(json_body={"kesalahan": str(exc)}) from exc

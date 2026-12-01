import pytest
from sqlalchemy import create_engine
from webtest import TestApp as Klien

from katalog import main
from katalog.models import Base


@pytest.fixture
def api():
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine)
    yield Klien(main({}, dbengine=engine))
    engine.dispose()


PENULIS = "/api/v1/penulis"
BUKU = "/api/v1/buku"


def test_crud_penulis(api):
    awal = api.post_json(PENULIS, {"nama": "Ayu"}, status=201).json
    url = f"{PENULIS}/{awal['id']}"
    assert api.get(PENULIS).json == [awal]
    assert api.get(url).json == awal
    assert api.put_json(url, {"nama": "Ayu Sari"}).json["nama"] == "Ayu Sari"
    api.delete(url, status=204)
    api.get(url, status=404)
    assert api.get(PENULIS).json == []


def test_crud_buku_dan_relasi(api):
    penulis = api.post_json(PENULIS, {"nama": "Mira"}).json
    data = {"judul": "Jalan Pagi", "penulis_id": penulis["id"]}
    buku = api.post_json(BUKU, data, status=201).json
    url = f"{BUKU}/{buku['id']}"
    assert api.get(BUKU).json == [buku]
    assert api.get(url).json == buku
    api.delete(f"{PENULIS}/{penulis['id']}", status=409)
    hasil = api.put_json(url, {"judul": "Jalan Sore"}).json
    assert hasil == {**buku, "judul": "Jalan Sore"}
    api.delete(url, status=204)
    api.get(url, status=404)
    assert api.get(BUKU).json == []


@pytest.mark.parametrize("url,data", [
    (PENULIS, {"nama": "   "}),
    (PENULIS, {"nama": "Mira", "id": 9}),
    (BUKU, {"judul": "Malam"}),
    (BUKU, {"judul": "Malam", "penulis_id": -1}),
])
def test_input_tidak_valid(api, url, data):
    assert "kesalahan" in api.post_json(url, data, status=400).json


def test_penulis_tidak_terdaftar(api):
    api.post_json(BUKU, {"judul": "Pagi", "penulis_id": 99}, status=409)
    assert api.get(BUKU).json == []

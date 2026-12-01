from marshmallow import Schema, fields, validate


class DataSchema(Schema):
    def keluaran(self, objek):
        data = self.dump(objek)
        # dump hanya melakukan serialisasi. Periksa juga isi respons.
        self.load({k: v for k, v in data.items() if k != "id"})
        if not isinstance(data["id"], int) or data["id"] < 1:
            raise ValueError("ID pada respons tidak valid.")
        return data


class PenulisSchema(DataSchema):
    id = fields.Integer(dump_only=True)
    nama = fields.String(required=True, validate=[
        validate.Length(max=100), validate.Regexp(r"^\s*\S")
    ])


class BukuSchema(DataSchema):
    id = fields.Integer(dump_only=True)
    judul = fields.String(required=True, validate=[
        validate.Length(max=200), validate.Regexp(r"^\s*\S")
    ])
    penulis_id = fields.Integer(required=True, strict=True,
                                validate=validate.Range(min=1, max=2147483647))

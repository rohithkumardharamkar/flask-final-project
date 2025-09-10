from marshmallow import Schema, fields, validate
from app.main.extensions import db


class SpecializationSchema(Schema):
    specialization_id = fields.UUID(dump_only=True)
    doctor_id = fields.UUID(required=True)
    specialization_name = fields.String(required=True,validate=validate.Length(min=2, max=100))
    clinic_location = fields.String(required=True,validate=validate.Length(min=2, max=150))
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


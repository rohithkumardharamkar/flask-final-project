from marshmallow import Schema, fields, validate

class UserSchema(Schema):
    user_id = fields.UUID(dump_only=True)
    user_name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    user_email = fields.Email(required=True, validate=validate.Length(max=150))
    user_mobile = fields.String(validate=validate.Length(max=15))
    user_password = fields.String(load_only=True, required=True, validate=validate.Length(min=8))
    role_id = fields.Integer(required=False)
    gender_id = fields.Integer(required=False)
    user_dob = fields.Date(allow_none=True)
    is_deleted = fields.Boolean(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

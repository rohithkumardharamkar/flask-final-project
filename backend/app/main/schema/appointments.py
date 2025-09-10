from marshmallow import Schema, fields, validate


class AppointmentSchema(Schema):
    appointment_id = fields.UUID(dump_only=True)
    patient_id = fields.UUID(required=True)
    doctor_id = fields.UUID(required=True)
    appointment_date = fields.Date(required=True)   
    appointment_time = fields.Time(required=True)  
    symptoms = fields.String(allow_none=True)
    status = fields.String(validate=validate.OneOf(['upcoming', 'accepted', 'rejected', 'completed', 'cancelled']),dump_default='upcoming')
    is_deleted = fields.Boolean(dump_only=True)  
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)

from datetime import datetime, timezone
import uuid
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Enum
from app.main.extensions import db


class Appointments(db.Model):
    __tablename__ = 'appointments'

    appointment_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.user_id', ondelete="CASCADE"), nullable=False)
    doctor_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.user_id', ondelete="CASCADE"), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)  
    appointment_time = db.Column(db.Time, nullable=False)  
    symptoms = db.Column(db.Text)
    status = db.Column(Enum('upcoming','accepted','rejected','completed','cancelled',name='appointment_status'),
        nullable=False,
        default='upcoming'
    )
    is_deleted = db.Column(db.Boolean, default=False, nullable=False) 
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),onupdate=lambda: datetime.now(timezone.utc))
    patient = db.relationship('Users', foreign_keys=[patient_id],backref='patient_appointments', lazy=True)
    doctor = db.relationship('Users', foreign_keys=[doctor_id],backref='doctor_appointments', lazy=True)

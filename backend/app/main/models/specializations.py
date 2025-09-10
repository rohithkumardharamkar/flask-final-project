import uuid
from app.main.extensions import db
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime, timezone


class Specializations(db.Model):
    __tablename__ = 'specializations'

    specialization_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    doctor_id = db.Column(
        UUID(as_uuid=True),
        db.ForeignKey('users.user_id', ondelete="CASCADE"),
        nullable=False,
        unique=True   
    )

    specialization_name = db.Column(db.String(100), nullable=False)
    clinic_location = db.Column(db.String(150), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),onupdate=lambda: datetime.now(timezone.utc))
    doctor = db.relationship('Users', backref=db.backref('specialization', uselist=False), lazy=True)

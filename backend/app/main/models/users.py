from datetime import datetime, timezone
import uuid
from sqlalchemy.dialects.postgresql import UUID
from app.main.extensions import db

class Users(db.Model):
    __tablename__ = 'users'

    user_id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_name = db.Column(db.String(100), nullable=False)
    user_email = db.Column(db.String(150), nullable=False, unique=True, index=True)
    user_mobile = db.Column(db.String(15), nullable=True, unique=True, index=True)
    user_password = db.Column(db.String(255), nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey('roles.role_id'), nullable=False)
    gender_id = db.Column(db.Integer, db.ForeignKey('genders.gender_id'), nullable=True)
    user_dob = db.Column(db.Date, nullable=True)
    is_deleted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    role = db.relationship('Roles', backref='users', lazy=True)
    gender = db.relationship('Genders', backref='users', lazy=True)

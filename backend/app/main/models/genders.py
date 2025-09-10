from app.main.extensions import db

class Genders(db.Model):
    __tablename__ = 'genders'
    gender_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    gender_name = db.Column(db.String(20), nullable=False, unique=True)

from app.main.extensions import db, bcrypt
from app.main.models.roles import Roles
from app.main.models.genders import Genders
from app.main.models.users import Users


def seed_initial_data():
    roles = ["Doctor", "Patient"]
    genders = ["Male", "Female", "Other"]

    for role_name in roles:
        if not Roles.query.filter_by(role_name=role_name).first():
            db.session.add(Roles(role_name=role_name))
    for gender_name in genders:
        if not Genders.query.filter_by(gender_name=gender_name).first():
            db.session.add(Genders(gender_name=gender_name))
    db.session.commit()

  

from sqlalchemy.exc import SQLAlchemyError, IntegrityError, DataError
from marshmallow import ValidationError
from app.main.models.users import Users
from app.main.schema.users import UserSchema
from app.main.models.users import Users
from app.main.models.specializations import Specializations
from app.main.extensions import db

user_schema = UserSchema()
users_schema = UserSchema(many=True)


def get_user_by_id(user_id):
    try:
        user = Users.query.get(user_id)
        if not user:
            return {"message": "User not found"}, 404
        return user_schema.dump(user), 200

    except ValidationError as ve:
        return {"message": f"Validation error: {ve.messages}"}, 400
    except DataError:
        return {"message": "Invalid user_id format"}, 400
    except IntegrityError:
        return {"message": "Database integrity error"}, 409
    except SQLAlchemyError as se:
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        return {"message": f"Unexpected error: {str(e)}"}, 500


def get_users_by_role(role_id):
    try:
        users = Users.query.filter_by(role_id=role_id).all()
        if not users:
            return {"message": "No users found for this role"}, 404
        return users_schema.dump(users), 200

    except ValidationError as ve:
        return {"message": f"Validation error: {ve.messages}"}, 400
    except DataError:
        return {"message": "Invalid role_id format"}, 400
    except IntegrityError:
        return {"message": "Database integrity error"}, 409
    except SQLAlchemyError as se:
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        return {"message": f"Unexpected error: {str(e)}"}, 500



def get_doctors_by_location(location: str):
    """
    Fetch all doctors with specialization details based on clinic_location.
    """
    doctors = (
        db.session.query(Users, Specializations)
        .join(Specializations, Specializations.doctor_id == Users.user_id)
        .filter(Specializations.clinic_location.ilike(f"%{location}%"))
        .all()
    )

    result = []
    for user, specialization in doctors:
        result.append({
            "doctor_id": str(user.user_id),
            "doctor_name": user.user_name,
            "email": user.user_email,
            "mobile": user.user_mobile,
            "specialization": specialization.specialization_name,
            "clinic_location": specialization.clinic_location,
        })

    return result
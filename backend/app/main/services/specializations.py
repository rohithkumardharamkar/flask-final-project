from sqlalchemy.exc import SQLAlchemyError, IntegrityError, DataError
from marshmallow import ValidationError
from sqlalchemy import or_
from app.main.models.specializations import Specializations
from app.main.schema.specializations import SpecializationSchema
from app.main.extensions import db
from app.main.models.users import Users



specialization_schema = SpecializationSchema()
specializations_schema = SpecializationSchema(many=True)


def add_specialization(data):
    try:
        specialization_data = specialization_schema.load(data)
        new_specialization = Specializations(**specialization_data)
        db.session.add(new_specialization)
        db.session.commit()
        return specialization_schema.dump(new_specialization), 201

    except ValidationError as ve:
        return {"message": f"Validation error: {ve.messages}"}, 400
    except IntegrityError:
        db.session.rollback()
        return {"message": "Integrity error while adding specialization"}, 409
    except SQLAlchemyError as se:
        db.session.rollback()
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        db.session.rollback()
        return {"message": f"Unexpected error: {str(e)}"}, 500





def get_specializations_by_doctor_id(doctor_id):
    try:
        specializations = Specializations.query.filter_by(doctor_id=doctor_id).all()
        if not specializations:
            return {"message": "No specializations found for this doctor"}, 404
        return specializations_schema.dump(specializations), 200

    except DataError:
        return {"message": "Invalid doctor_id format"}, 400
    except SQLAlchemyError as se:
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        return {"message": f"Unexpected error: {str(e)}"}, 500


def get_specializations_by_clinic_location(location):
    try:
        specializations = Specializations.query.filter_by(clinic_location=location).all()
        if not specializations:
            return {"message": "No specializations found at this clinic location"}, 404
        return specializations_schema.dump(specializations), 200

    except DataError:
        return {"message": "Invalid location format"}, 400
    except SQLAlchemyError as se:
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        return {"message": f"Unexpected error: {str(e)}"}, 500


def update_specialization(specialization_id, data):
    try:
        specialization = Specializations.query.get(specialization_id)
        if not specialization:
            return {"message": "Specialization not found"}, 404

        updated_data = specialization_schema.load(data, partial=True)

        for key, value in updated_data.items():
            setattr(specialization, key, value)

        db.session.commit()
        return specialization_schema.dump(specialization), 200

    except ValidationError as ve:
        return {"message": f"Validation error: {ve.messages}"}, 400
    except IntegrityError:
        db.session.rollback()
        return {"message": "Integrity error while updating specialization"}, 409
    except DataError:
        return {"message": "Invalid specialization ID format"}, 400
    except SQLAlchemyError as se:
        db.session.rollback()
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        db.session.rollback()
        return {"message": f"Unexpected error: {str(e)}"}, 500
    
    
def get_doctors_by_location_or_specialization(clinic_location=None, specialization_name=None):
    """
    Fetch doctors filtered by clinic_location OR specialization_name.
    Returns all doctors if no filter is provided.
    """
    query = db.session.query(Users, Specializations).join(
        Specializations, Specializations.doctor_id == Users.user_id
    )

    filters = []
    if clinic_location:
        filters.append(Specializations.clinic_location.ilike(f"%{clinic_location}%"))
    if specialization_name:
        filters.append(Specializations.specialization_name.ilike(f"%{specialization_name}%"))

    if filters:
        query = query.filter(or_(*filters))  

    doctors = query.all()

    return [
        {
            "user_id": str(user.user_id),
            "user_name": user.user_name,
            "user_email": user.user_email,
            "user_mobile": user.user_mobile,
            "specialization_name": spec.specialization_name,
            "clinic_location": spec.clinic_location,
        }
        for user, spec in doctors
    ]
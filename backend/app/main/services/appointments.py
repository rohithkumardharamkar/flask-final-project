from sqlalchemy.exc import SQLAlchemyError, IntegrityError, DataError
from marshmallow import ValidationError
from app.main.models.appointments import Appointments
from app.main.schema.appointments import AppointmentSchema
from app.main.extensions import db

appointment_schema = AppointmentSchema()
appointments_schema = AppointmentSchema(many=True)


def add_appointment(data):
    try:
        appointment_data = appointment_schema.load(data)   
        new_appointment = Appointments(**appointment_data)
        db.session.add(new_appointment)
        db.session.commit()
        return appointment_schema.dump(new_appointment), 201

    except ValidationError as ve:
        return {"message": f"Validation error: {ve.messages}"}, 400
    except IntegrityError:
        db.session.rollback()
        return {"message": "Integrity error while adding appointment"}, 409
    except SQLAlchemyError as se:
        db.session.rollback()
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        db.session.rollback()
        return {"message": f"Unexpected error: {str(e)}"}, 500


def update_appointment(appointment_id, data):
    try:
        appointment = Appointments.query.get(appointment_id)
        if not appointment or appointment.is_deleted:
            return {"message": "Appointment not found"}, 404

        for key, value in data.items():
            setattr(appointment, key, value)

        db.session.commit()
        return appointment_schema.dump(appointment), 200

    except ValidationError as ve:
        return {"message": f"Validation error: {ve.messages}"}, 400
    except IntegrityError:
        db.session.rollback()
        return {"message": "Integrity error while updating appointment"}, 409
    except SQLAlchemyError as se:
        db.session.rollback()
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        db.session.rollback()
        return {"message": f"Unexpected error: {str(e)}"}, 500


def delete_appointment(appointment_id):
    try:
        appointment = Appointments.query.get(appointment_id)
        if not appointment or appointment.is_deleted:
            return {"message": "Appointment not found"}, 404

        appointment.is_deleted = True 
        db.session.commit()
        return {"message": "Appointment deleted successfully"}, 200

    except IntegrityError:
        db.session.rollback()
        return {"message": "Integrity error while deleting appointment"}, 409
    except SQLAlchemyError as se:
        db.session.rollback()
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        db.session.rollback()
        return {"message": f"Unexpected error: {str(e)}"}, 500



def get_appointments_by_user_id(user_id):
    try:
        appointments = Appointments.query.filter_by(
            patient_id=user_id, is_deleted=False
        ).all()

        if not appointments:
            return {"message": "No appointments found for this user"}, 404

        result = []
        for appt in appointments:
            result.append({
                "appointment_id": str(appt.appointment_id),
                "appointment_date": appt.appointment_date.isoformat(),
                "appointment_time": appt.appointment_time.strftime("%H:%M"),
                "symptoms": appt.symptoms,
                "status": appt.status,
                "doctor_id": str(appt.doctor_id),
                "doctor_name": appt.doctor.user_name if appt.doctor else None,
            })

        return result, 200

    except SQLAlchemyError as se:
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        return {"message": f"Unexpected error: {str(e)}"}, 500




def get_appointments_by_doctor_id(doctor_id):
    try:
        appointments = Appointments.query.filter_by(doctor_id=doctor_id, is_deleted=False).all()
        if not appointments:
            return {"message": "No appointments found for this doctor"}, 404
        return appointments_schema.dump(appointments), 200

    except SQLAlchemyError as se:
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        return {"message": f"Unexpected error: {str(e)}"}, 500



def change_appointment_status(appointment_id, new_status):
    try:
        appointment = Appointments.query.get(appointment_id)
        if not appointment or appointment.is_deleted:
            return {"message": "Appointment not found"}, 404

        if new_status not in ['upcoming', 'accepted', 'rejected', 'completed', 'cancelled']:
            return {"message": "Invalid status value"}, 400

        appointment.status = new_status
        db.session.commit()
        return appointment_schema.dump(appointment), 200

    except IntegrityError:
        db.session.rollback()
        return {"message": "Integrity error while changing status"}, 409
    except SQLAlchemyError as se:
        db.session.rollback()
        return {"message": f"Database error: {str(se)}"}, 500
    except Exception as e:
        db.session.rollback()
        return {"message": f"Unexpected error: {str(e)}"}, 500

from flask import request
from flask_restx import Resource
from flask_jwt_extended import jwt_required
from app.main.dtos.appointments import AppointmentDTO
from  app.main.utils.decorators import role_required

from app.main.services.appointments import (
    add_appointment,
    update_appointment,
    delete_appointment,
    get_appointments_by_user_id,
    get_appointments_by_doctor_id,
    change_appointment_status
)

appointment_route = AppointmentDTO.api


@appointment_route.route("")
class AppointmentCreate(Resource):
    @jwt_required()
    @role_required("Patient") 
    def post(self):
        """Create a new appointment"""
        data = request.get_json()
        response, status = add_appointment(data)
        return response, status


@appointment_route.route("/<uuid:appointment_id>")
class AppointmentUpdateDelete(Resource):
    @jwt_required()
    @role_required("Patient", "Admin")  
    def patch(self, appointment_id):
        """Update an appointment"""
        data = request.get_json()
        response, status = update_appointment(appointment_id, data)
        return response, status

    @jwt_required()
    @role_required("Patient", "Admin")  
    def delete(self, appointment_id):
        """Delete (soft delete) an appointment"""
        response, status = delete_appointment(appointment_id)
        return response, status


@appointment_route.route("/user/<uuid:user_id>")
class AppointmentByUser(Resource):
    @jwt_required()
    def get(self, user_id):
        """Get all appointments for a patient"""
        response, status = get_appointments_by_user_id(user_id)
        return response, status


@appointment_route.route("/doctor/<uuid:doctor_id>")
class AppointmentByDoctor(Resource):
    def get(self, doctor_id):
        """Get all appointments for a doctor"""
        response, status = get_appointments_by_doctor_id(doctor_id)
        return response, status


@appointment_route.route("/<uuid:appointment_id>/status")
class AppointmentStatus(Resource):
    def patch(self, appointment_id):
        """Change status of an appointment"""
        data = request.get_json()
        new_status = data.get("status")
        response, status = change_appointment_status(appointment_id, new_status)
        return response, status

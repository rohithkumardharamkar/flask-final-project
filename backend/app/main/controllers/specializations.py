from flask import request
from flask_restx import Resource
from flask_jwt_extended import jwt_required
from app.main.dtos.specializations import SpecializationDTO
from app.main.services.specializations import (
    add_specialization,
    get_specializations_by_doctor_id,
    get_specializations_by_clinic_location,
    update_specialization,
    get_doctors_by_location_or_specialization
)
from app.main.utils.decorators import role_required
specialization_route = SpecializationDTO.api


@specialization_route.route("")
class SpecializationList(Resource):
    @jwt_required()
    def post(self):
        """Add a new specialization"""
        data = request.get_json()
        response, status = add_specialization(data)
        return response, status


@specialization_route.route("/doctor/<uuid:doctor_id>")
class SpecializationByDoctor(Resource):
    @jwt_required()
    def get(self, doctor_id):
        """Get all specializations for a given doctor"""
        response, status = get_specializations_by_doctor_id(doctor_id)
        return response, status


@specialization_route.route("/clinic/<string:location>")
class SpecializationByClinic(Resource):
    @jwt_required()
    def get(self, location):
        """Get all specializations by clinic location"""
        response, status = get_specializations_by_clinic_location(location)
        return response, status


@specialization_route.route("/<uuid:specialization_id>")
class SpecializationUpdate(Resource):
    @jwt_required()
    @role_required("Doctor")  
    def patch(self, specialization_id):
        """Update a specialization"""
        data = request.get_json()
        response, status = update_specialization(specialization_id, data)
        return response, status


@specialization_route.route("/search")
class SpecializationByLocationAndName(Resource):
    @jwt_required()
    def get(self):
        """Get doctors by clinic location and/or specialization name"""
        location = request.args.get("location", "").strip()
        specialization = request.args.get("specialization", "").strip()

        doctors = get_doctors_by_location_or_specialization(location, specialization)

        if not doctors:
            return {"message": "No doctors found"}, 404

        return {"doctors": doctors}, 200

from flask_restx import Resource
from flask_jwt_extended import jwt_required
from app.main.dtos.users import UserDTO
from app.main.services.users import get_user_by_id, get_users_by_role,get_doctors_by_location
from app.main.utils.decorators import role_required
user_route = UserDTO.api


@user_route.route("/<uuid:user_id>")
class UserById(Resource):
    @jwt_required()
    @role_required("Doctor", "Patient")  
    def get(self, user_id):
        """Get a user by user_id"""
        response, status = get_user_by_id(user_id)
        return response, status


@user_route.route("/role/<int:role_id>")
class UsersByRole(Resource):
    def get(self, role_id):
        """Get all users by role_id"""
        response, status = get_users_by_role(role_id)
        return response, status




@user_route.route("/doctors/location/<string:location>")
class DoctorsByLocation(Resource):
    def get(self, location):
        """Get doctors by clinic location"""
        response, status = get_doctors_by_location(location)
        return response, status

from flask import request
from flask_restx import Resource
from app.main.dtos.users import UserDTO
from app.main.services.auth import register_user,login_user
auth_route = UserDTO.api


@auth_route.route('/register')
class UserRegistration(Resource):
    def post(self):
        """Register a new user"""
        data = request.get_json()
        response, status = register_user(data)
        return response, status


@auth_route.route('/login')
class UserLogin(Resource):
    def post(self):
        """Login user and return JWT"""
        data = request.get_json()
        response, status = login_user(data)
        return response, status


from flask_restx import Resource
from app.main.dtos.roles import RoleDTO
from app.main.services.roles import get_all_roles

role_route = RoleDTO.api

@role_route.route('')
class RoleList(Resource):
    def get(self):
        """Get all roles"""
        response = get_all_roles()
        if isinstance(response, tuple):
            return response
        return {"status": "success", "data": response}, 200

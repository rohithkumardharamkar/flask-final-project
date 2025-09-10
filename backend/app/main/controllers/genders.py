from flask_restx import Resource
from app.main.dtos.genders import GenderDTO
from app.main.services.genders import get_all_genders

gender_route = GenderDTO.api

@gender_route.route('')
class GenderList(Resource):
    def get(self):
        """Get all genders"""
        response = get_all_genders()
        if isinstance(response, tuple):
            return response
        return {"status": "success", "data": response}, 200

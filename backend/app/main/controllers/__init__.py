from flask import Blueprint
from flask_restx import Api
from app.main.controllers.auth import auth_route
from app.main.controllers.genders import gender_route
from app.main.controllers.roles import role_route
from app.main.controllers.users import user_route
from app.main.controllers.specializations import specialization_route
from app.main.controllers.appointments import appointment_route

blueprint = Blueprint('api', __name__)

api = Api(
    blueprint,
    title='Doctor-Patient Management API',
    version='1.0',
    description='APIs for managing users, doctors, patients, appointments, roles, and specializations.'
)

api.add_namespace(auth_route)
api.add_namespace(role_route)
api.add_namespace(gender_route)
api.add_namespace(user_route)
api.add_namespace(appointment_route)
api.add_namespace(specialization_route)

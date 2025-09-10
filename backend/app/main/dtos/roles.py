from flask_restx import Namespace

class RoleDTO:
    api = Namespace('roles', description='Role related operations')

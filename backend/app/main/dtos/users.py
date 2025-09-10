from flask_restx import Namespace 
class UserDTO: 
    api = Namespace('users', description='User related operations')
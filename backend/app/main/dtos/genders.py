from flask_restx import Namespace

class GenderDTO:
    api = Namespace('genders', description='Gender related operations')

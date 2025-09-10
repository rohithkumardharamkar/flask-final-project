from flask_restx import Namespace

class SpecializationDTO:
    api = Namespace('specializations', description='Doctor specialization operations')

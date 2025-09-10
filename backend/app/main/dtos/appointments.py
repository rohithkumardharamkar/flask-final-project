from flask_restx import Namespace

class AppointmentDTO:
    api = Namespace('appointments', description='Appointment related operations')

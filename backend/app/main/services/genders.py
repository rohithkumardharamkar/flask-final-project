from app.main.models import Genders
from sqlalchemy.exc import SQLAlchemyError



def get_all_genders():

    try:
        genders = Genders.query.all()
        return [{"gender_id": g.gender_id, "gender_name": g.gender_name} for g in genders]
    except SQLAlchemyError as e:
        return {"error": "Failed to fetch genders", "details": str(e)}, 500

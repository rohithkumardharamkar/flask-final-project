from app.main.models import Roles, Genders
from sqlalchemy.exc import SQLAlchemyError

def get_all_roles():

    try:
        roles = Roles.query.all()
        return [{"role_id": r.role_id, "role_name": r.role_name} for r in roles]
    except SQLAlchemyError as e:
        return {"error": "Failed to fetch roles", "details": str(e)}, 500


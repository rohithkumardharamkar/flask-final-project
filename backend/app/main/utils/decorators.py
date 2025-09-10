from functools import wraps
from flask_jwt_extended import get_jwt_identity
from flask import jsonify
from app.main.models.users import Users
from app.main.models.roles import Roles
from app.main.extensions import db

def role_required(*roles):
    def wrapper(fn):
        @wraps(fn)
        def decorated_view(*args, **kwargs):
            current_user_id = get_jwt_identity()
            if not current_user_id:
                return jsonify({"message": "Unauthorized"}), 401
            user = db.session.get(Users, current_user_id)
            if not user:
                return jsonify({"message": "User not found"}), 404
            role = db.session.get(Roles, user.role_id)
            if not role or role.role_name not in roles:
                return jsonify({"message": "Forbidden: Insufficient role"}), 403
            return fn(*args, **kwargs)
        return decorated_view
    return wrapper

from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from marshmallow import ValidationError
from app.main.models.users import Users
from app.main.schema.users import UserSchema
from app.main.extensions import db, bcrypt
from flask_jwt_extended import create_access_token
from datetime import  timedelta
from app.main.models.roles import Roles 
from app.main.models.genders import Genders 



user_schema = UserSchema()

def register_user(data):
    try:
        print(data)
        validated_data = user_schema.load(data)
        print(validated_data)

        name = validated_data['user_name']
        email = validated_data['user_email']
        password = validated_data['user_password']

        role_id = validated_data.get('role_id')
        gender_id = validated_data.get('gender_id')

        if Users.query.filter_by(user_email=email).first():
            return {'message': 'User with this email already exists'}, 400

        if not role_id:
            default_role = Roles.query.filter_by(role_name='User').first()
            if not default_role:
                return {'message': 'Default role not found'}, 500
            role_id = default_role.role_id

        if not Roles.query.get(role_id):
            return {'message': 'Invalid role_id'}, 400

        if gender_id and not Genders.query.get(gender_id):
            return {'message': 'Invalid gender_id'}, 400

        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        new_user = Users(
            user_name=name,
            user_email=email,
            user_password=hashed_password,
            role_id=role_id,
            gender_id=gender_id
        )

        db.session.add(new_user)
        db.session.commit()

        response = user_schema.dump(new_user)
        response.pop('user_password', None)

        return {'message': 'User registered successfully', 'user': response}, 201

    except ValidationError as err:
        return {'message': 'Validation failed', 'errors': err.messages}, 400
    except IntegrityError:
        db.session.rollback()
        return {'message': 'Database integrity error'}, 400
    except SQLAlchemyError as e:
        db.session.rollback()
        return {'message': 'Database error', 'error': str(e)}, 500
    except Exception as e:
        db.session.rollback()
        return {'message': 'Unexpected error', 'error': str(e)}, 500


def login_user(data):
    try:
        email = data.get('user_email')
        password = data.get('user_password')

        if not email or not password:
            return {'message': 'Email and password are required'}, 400

        user = Users.query.filter_by(user_email=email).first()
        if not user:
            return {'message': 'Invalid email or password'}, 401

        if not bcrypt.check_password_hash(user.user_password, password):
            return {'message': 'Invalid email or password'}, 401

        access_token = create_access_token(identity=str(user.user_id), expires_delta=timedelta(hours=12))

        response = user_schema.dump(user)
        response.pop('user_password', None)

        return {
            'message': 'Login successful',
            'access_token': access_token,
            'user': response
        }, 200

    except SQLAlchemyError as e:
        return {'message': 'Database error', 'error': str(e)}, 500
    except Exception as e:
        return {'message': 'Unexpected error', 'error': str(e)}, 500

































































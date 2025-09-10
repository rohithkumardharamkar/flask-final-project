from flask import Flask
from flask_cors import CORS
from app.main.extensions import db, jwt
from app.main.config import Config
from app.main.controllers import blueprint
from app.main.models import *
from app.main.seeders.initial_seeder import seed_initial_data 

def create_app():
    app = Flask(__name__)
    CORS(app, supports_credentials=True)
    app.config.from_object(Config)
    db.init_app(app)
    jwt.init_app(app)
    app.register_blueprint(blueprint)
    with app.app_context():
        db.create_all()
        seed_initial_data()
    return app
app = create_app()

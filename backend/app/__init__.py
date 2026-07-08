from flask import Flask
from flask_migrate import Migrate
from app.config.config import Config
from app.extensions import db

from app.models import *

from app.routes.department_routes import department_bp
from app.models.user import User
from app.routes.subject_routes import subject_bp
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(department_bp)
    app.register_blueprint(subject_bp)

    @app.route("/")
    def home():
        return {
            "message": "Smart Attendance Backend is Running 🚀"
        }

    return app
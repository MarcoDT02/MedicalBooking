import os
from errors import register_error_handlers
from flask import Flask
from flask_jwt_extended import JWTManager
from models import db
from routes import api_bp

def create_app(test_config=None):
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_SECRET_KEY"] = os.environ.get("JWT_SECRET_KEY")

    if test_config is not None:
        app.config.update(test_config)

    if not app.config["SQLALCHEMY_DATABASE_URI"]:
        raise RuntimeError(
            "DATABASE_URL is not set. Define it as an environment variable "
            "(see .env.example)."
        )

    if not app.config["JWT_SECRET_KEY"]:
        raise RuntimeError(
            "JWT_SECRET_KEY is not set. Define it as an environment variable "
            "(see .env.example)."
        )

    jwt = JWTManager(app)
    db.init_app(app)

    register_error_handlers(app, jwt=jwt)
    app.register_blueprint(api_bp)

    with app.app_context():
        db.create_all()

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
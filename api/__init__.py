from flask import Flask
from .config import CONFIGS
from .extensions import db, migrate
from .main import auth_bp


def create_app(config_name):
    app = Flask(__name__)
    app.config.from_object(CONFIGS[config_name])
    

    if not app.config["JWT_SECRET"]:
        raise RuntimeError("JWT_SECRET is missing. Check your .env file.")

  
    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(auth_bp)

    return app
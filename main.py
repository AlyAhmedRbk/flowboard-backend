from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config.settings import Config
from infrastructure.db import db
from routes.routes import api

from middleware.error_handler import handle_exception
from middleware.logger import log_request

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app)

    db.init_app(app)
    JWTManager(app)

    # ROUTES
    app.register_blueprint(api, url_prefix="/api")

    # MIDDLEWARES
    app.register_error_handler(Exception, handle_exception)

    @app.before_request
    def before():
        log_request()

    with app.app_context():
        db.create_all()

    return app
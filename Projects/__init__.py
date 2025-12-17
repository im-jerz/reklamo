
from flask import Flask


def create_app():
    app = Flask(__name__)
    from Projects.auth.auth import auth_bp
    app.register_blueprint(auth_bp)
    return app

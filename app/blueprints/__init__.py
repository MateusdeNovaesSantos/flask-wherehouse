from flask import Flask
from .main import main_bp
from .auth import auth_bp
from .inventory import inventory_bp
from .api import api_bp

def register_blueprints(app: Flask) -> None:
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(api_bp)
    
    return None
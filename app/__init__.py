from flask import Flask
from .blueprints import register_blueprints
from .extensions import login_manager, db, migrate
from config import Config

def create_app(config_class: Config):
    
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    
    register_blueprints(app)
    
    return app
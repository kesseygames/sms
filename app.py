
import os
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv
from flask import Flask 
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_bcrypt import Bcrypt

db = SQLAlchemy()

def _required_env(name: str) -> str:
    value = os.getenv(name)
    if value is None:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value

def create_app():
    app=Flask(__name__,template_folder='templates')

    load_dotenv(Path(__file__).with_name(".env"))
    DB_USER = _required_env("DB_USER")
    DB_PASSWORD = _required_env("DB_PASSWORD")
    DB_HOST = _required_env("DB_HOST")
    DB_NAME = _required_env("DB_NAME")
    DB_PORT = _required_env("DB_PORT")
    app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+pymysql://{DB_USER}:{quote_plus(DB_PASSWORD)}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    app.config['SQLALCHEMY_ENGINE_OPTIONS'] ={
        "connect_args": {
            "ssl": {
                "ssl_mode": "required"
            }            
        }
    }
    app.config['SECRET_KEY']='dirjsdhjdivohsdv'

    db.init_app(app)


    login_manager=LoginManager()
    login_manager.init_app(app)

    from model import User

    @login_manager.user_loader
    def load_user(pid):
        return User.query.get(pid)
   
    @login_manager.unauthorized_handler
    def sginUp():
        return  "Unauthorized access. Please log in to continue.", 401
    
    
    bcrypt=Bcrypt(app)

    from route import register_route

    register_route(app, db,bcrypt)

    migrate=Migrate(app,db)

    return app
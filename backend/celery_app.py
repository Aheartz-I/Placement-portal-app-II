from flask import Flask
from config import Config
from models import db
from mail import mail

def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    mail.init_app(app)

    return app
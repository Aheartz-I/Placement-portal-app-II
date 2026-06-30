from flask import Flask
from config import Config
from models import db
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.company import company_bp
from routes.student import student_bp

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

app.register_blueprint(auth_bp, url_prefix="/auth")

app.register_blueprint(admin_bp, url_prefix="/admin")

app.register_blueprint(company_bp, url_prefix="/company")

app.register_blueprint(student_bp, url_prefix="/student")

@app.route("/")

def home():
    return "Placement Portal Application V2"


if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask
from config import Config
from models import db
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.company import company_bp
from routes.student import student_bp

from tasks import test_task

from cache_config import cache

from flask_cors import CORS

from mail import mail

app = Flask(__name__)

CORS(
    app,
    supports_credentials=True,
    origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
        ]
)

app.config.from_object(Config)



cache.init_app(app)

db.init_app(app)

mail.init_app(app)

app.register_blueprint(auth_bp, url_prefix="/auth")

app.register_blueprint(admin_bp, url_prefix="/admin")

app.register_blueprint(company_bp, url_prefix="/company")

app.register_blueprint(student_bp, url_prefix="/student")

@app.route("/")

def home():
    return "Placement Portal Application V2"




@app.route("/test-task")
def run_test_task():

    task = test_task.delay()

    return{
        "message": "Task submitted successfully",
        "task_id": task.id
    }, 200




if __name__ == "__main__":
    app.run(debug=True)





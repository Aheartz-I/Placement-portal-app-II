from app import app
from models import db
from models.user import User
from werkzeug.security import generate_password_hash

with app.app_context():
    db.create_all()

    admin = User.query.filter_by(email="admin@placement.com").first()

    if admin is None:
        admin = User(
            email="admin@placement.com",
            password=generate_password_hash("admin123"),
            role="admin"
        )

        db.session.add(admin)
        db.session.commit()

        print("Database created successfully.")
        print("Admin user created successfully.")

    else:
        print("Database already exists.")
        print("Admin user already exists.")
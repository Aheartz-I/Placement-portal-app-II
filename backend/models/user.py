from datetime import datetime
from . import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password = db.Column(db.String(255), nullable=False)

    role = db.Column(db.String(20), nullable=False)

    is_active = db.Column(db.Boolean, default=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    student = db.relationship(
        "Student",
        back_populates="user",
        uselist=False
    )

    company = db.relationship(
        "Company",
        back_populates="user",
        uselist=False
    )

    def __repr__(self):
        return f"<User {self.email}>"
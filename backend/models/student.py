from datetime import datetime
from . import db


class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), unique=True, nullable=False)

    full_name = db.Column(db.String(100), nullable=False)

    branch = db.Column(db.String(100), nullable=False)

    cgpa = db.Column(db.Float, nullable=False)

    current_year = db.Column(db.Integer, nullable=False)

    phone = db.Column(db.String(15), nullable=False)

    skills = db.Column(db.Text)

    education = db.Column(db.Text)

    experience = db.Column(db.Text)
    
    resume = db.Column(db.String(255))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="student")

    def __repr__(self):
        return f"<Student {self.full_name}>"
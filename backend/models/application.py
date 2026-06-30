from datetime import datetime
from . import db


class Application(db.Model):
    __tablename__ = "applications"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    job_position_id = db.Column(
        db.Integer,
        db.ForeignKey("job_positions.id"),
        nullable=False
    )

    application_date = db.Column(db.DateTime, default=datetime.utcnow)

    status = db.Column(db.String(30), default="Applied")

    feedback = db.Column(db.Text)

    student = db.relationship("Student", backref="applications")

    job_position = db.relationship("JobPosition", backref="applications")

    interview_schedule = db.Column(db.String(255))

    company_feedback = db.Column(db.Text)
    def __repr__(self):
        return f"<Application {self.id}>"
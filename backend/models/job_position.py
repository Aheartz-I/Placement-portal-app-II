from datetime import datetime
from . import db


class JobPosition(db.Model):
    __tablename__ = "job_positions"

    id = db.Column(db.Integer, primary_key=True)

    company_id = db.Column(
        db.Integer,
        db.ForeignKey("companies.id"),
        nullable=False
    )

    drive_name = db.Column(
        db.String(150),
        nullable=False
    )

    title = db.Column(db.String(100), nullable=False)

    description = db.Column(db.Text)

    eligibility_criteria = db.Column(db.Text)

    salary = db.Column(db.Float)

    location = db.Column(db.String(100))

    skills_required = db.Column(db.Text)

    application_deadline = db.Column(db.Date)

    status = db.Column(
        db.String(20),
        default="Pending"
    )

    approval_status = db.Column(
        db.Boolean,
        default=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    company = db.relationship(
        "Company",
        backref="job_positions"
    )

    def __repr__(self):
        return f"<JobPosition {self.title}>"
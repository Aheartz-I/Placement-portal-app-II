from . import db


class Placement(db.Model):
    __tablename__ = "placements"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    company_id = db.Column(
        db.Integer,
        db.ForeignKey("companies.id"),
        nullable=False
    )

    job_position_id = db.Column(
        db.Integer,
        db.ForeignKey("job_positions.id"),
        nullable=False
    )

    salary = db.Column(db.Float)

    joining_date = db.Column(db.Date)

    student = db.relationship("Student", backref="placements")

    company = db.relationship("Company", backref="placements")

    job_position = db.relationship("JobPosition", backref="placements")

    def __repr__(self):
        return f"<Placement {self.id}>"
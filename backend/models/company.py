from datetime import datetime
from . import db


class Company(db.Model):
    __tablename__ = "companies"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    company_name = db.Column(db.String(150), nullable=False)

    industry = db.Column(db.String(100), nullable=False)

    location = db.Column(db.String(100), nullable=False)

    website = db.Column(db.String(200))

    hr_contact = db.Column(db.String(100), nullable=False)

    approval_status = db.Column(db.Boolean, default=False)

    is_blacklisted = db.Column(db.Boolean, default=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship("User", back_populates="company")

    def __repr__(self):
        return f"<Company {self.company_name}>"
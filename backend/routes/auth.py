from flask import Blueprint, request, jsonify, session

from werkzeug.security import generate_password_hash, check_password_hash

from models import db
from models.user import User
from models.student import Student
from models.company import Company

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def auth_home():
    return "Authentication Module"


@auth_bp.route("/register/student", methods=["POST"])
def register_student():

    data = request.get_json()

    email = data.get("email")

    if User.query.filter_by(email=email).first():
        return jsonify({"message": "Email already exists"}), 400

    user = User(
        email=email,
        password=generate_password_hash(data.get("password")),
        role="student"
    )

    db.session.add(user)
    db.session.commit()

    student = Student(
        user_id=user.id,
        full_name=data.get("full_name"),
        branch=data.get("branch"),
        cgpa=data.get("cgpa"),
        current_year=data.get("current_year"),
        phone=data.get("phone"),
        skills=data.get("skills"),
        resume=""
    )

    db.session.add(student)
    db.session.commit()

    return jsonify({"message": "Student registered successfully"}), 201



@auth_bp.route("/register/company", methods=["POST"])
def register_company():

    data = request.get_json()

    email = data.get("email")

    if User.query.filter_by(email=email).first():
        return jsonify({"message": "Email already exists"}), 400

    user = User(
        email=email,
        password=generate_password_hash(data.get("password")),
        role="company"
    )

    db.session.add(user)
    db.session.commit()

    company = Company(
        user_id=user.id,
        company_name=data.get("company_name"),
        industry=data.get("industry"),
        location=data.get("location"),
        website=data.get("website"),
        hr_contact=data.get("hr_contact"),

        approval_status=False,
        is_blacklisted=False
    )

    db.session.add(company)
    db.session.commit()

    return jsonify({
        "message": "Company registered successfully. Waiting for admin approval."
    }), 201



@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({"message": "Invalid email or password"}), 401

    if not check_password_hash(user.password, password):
        return jsonify({"message": "Invalid email or password"}), 401



    session["user_id"] = user.id
    session["role"] = user.role

    

    if user.role == "admin":
        return jsonify({
            "message": "Admin login successful",
            "dashboard": "admin"
        }), 200

    

    if user.role == "student":

        if not user.is_active:
            return jsonify({
                "message": "Student account is deactivated"
            }), 403
        
        return jsonify({
            "message": "Student login successful",
            "dashboard": "student"
        }), 200

    

    if user.role == "company":

        company = Company.query.filter_by(user_id=user.id).first()

        if company.is_blacklisted:
            return jsonify({
                "message": "Company account is blacklisted"
            }), 403

        if not company.approval_status:
            return jsonify({
                "message": "Waiting for admin approval"
            }), 403

        return jsonify({
            "message": "Company login successful",
            "dashboard": "company"
        }), 200

    return jsonify({"message": "Unknown user role"}), 400



@auth_bp.route("/admin/approve-company/<int:company_id>", methods=["PUT"])
def approve_company(company_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.get(company_id)

    if not company:
        return jsonify({"message": "Company not found"}), 404

    company.approval_status = True

    db.session.commit()

    return jsonify({
        "message": "Company approved successfully"
    }), 200
from flask import Blueprint, jsonify, session, request

from models.student import Student
from models.company import Company
from models.job_position import JobPosition
from models.application import Application
from sqlalchemy import or_
from models import db

from cache_config import cache

from flask import session

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/dashboard", methods=["GET"])
def dashboard():

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403
    
    dashboard_data = {
        "total_students": Student.query.count(),
        "total_companies": Company.query.count(),
        "total_jobs": JobPosition.query.count(),
        "total_applications": Application.query.count()
    }

    return jsonify(dashboard_data), 200




@admin_bp.route("/companies", methods=["GET"])
def get_companies():

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    companies = Company.query.all()

    company_list = []

    for company in companies:

        company_list.append({
            "id": company.id,
            "company_name": company.company_name,
            "email": company.user.email,
            "location": company.location,
            "website": company.website,
            "hr_contact": company.hr_contact,
            "approval_status": company.approval_status,
            "is_blacklisted": company.is_blacklisted
        })

    return jsonify(company_list), 200



@admin_bp.route("/companies/search", methods=["GET"])
def search_companies():

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    keyword = request.args.get("keyword", "")

    companies = Company.query.filter(
        or_(
            Company.company_name.ilike(f"%{keyword}%"),
            Company.industry.ilike(f"%{keyword}%")
        )
    ).all()

    company_list = []

    for company in companies:
        company_list.append({
            "id": company.id,
            "company_name": company.company_name,
            "email": company.user.email,
            "industry": company.industry,
            "location": company.location,
            "approval_status": company.approval_status,
            "is_blacklisted": company.is_blacklisted
        })

    return jsonify(company_list), 200



@admin_bp.route("/students", methods=["GET"])
def get_students():

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    students = Student.query.all()

    student_list = []

    for student in students:

        student_list.append({
            "id": student.id,
            "full_name": student.full_name,
            "email": student.user.email,
            "branch": student.branch,
            "cgpa": student.cgpa,
            "current_year": student.current_year,
            "phone": student.phone,
            "skills": student.skills,
            "is_active": student.user.is_active
        })

    return jsonify(student_list), 200



@admin_bp.route("/students/search", methods=["GET"])
def search_students():

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    keyword = request.args.get("keyword", "")

    students = Student.query.filter(
        or_(
            Student.full_name.ilike(f"%{keyword}%"),
            Student.branch.ilike(f"%{keyword}%"),
            Student.phone.ilike(f"%{keyword}%")
        )
    ).all()

    student_list = []

    for student in students:
        student_list.append({
            "id": student.id,
            "full_name": student.full_name,
            "email": student.user.email,
            "branch": student.branch,
            "cgpa": student.cgpa,
            "current_year": student.current_year,
            "phone": student.phone,
            "skills": student.skills,
            "is_active": student.user.is_active
            
        })

    return jsonify(student_list), 200



@admin_bp.route("/companies/blacklist/<int:company_id>", methods=["PUT"])
def blacklist_company(company_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.get(company_id)

    if company is None:
        return jsonify({"message": "Company not found"}), 404

    company.is_blacklisted = True

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Company blacklisted successfully"
    }), 200



@admin_bp.route("/companies/reject/<int:company_id>", methods=["PUT"])
def reject_company(company_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.get(company_id)

    if company is None:
        return jsonify({"message": "Company not found"}), 404

    
    company.approval_status = False

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Company rejected successfully"
    }), 200



@admin_bp.route("/companies/approve/<int:company_id>", methods=["PUT"])
def approve_company(company_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.get(company_id)

    if company is None:
        return jsonify({"message": "Company not found"}), 404

    company.approval_status = True

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Company approved successfully"
    }), 200


@admin_bp.route("/jobs", methods=["GET"])
def get_jobs():

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    jobs = JobPosition.query.all()

    job_list = []

    for job in jobs:
        job_list.append({
            "id": job.id,
            "drive_name": job.drive_name,
            "title": job.title,
            "company": job.company.company_name,
            "status": job.status,
            "approval_status": job.approval_status
        })

    return jsonify(job_list), 200




@admin_bp.route("/applications", methods=["GET"])
def get_applications():

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    applications = Application.query.all()

    application_list = []

    for application in applications:
        application_list.append({

            "id": application.id,

            "student_name": application.student.full_name,

            "drive_name": application.job_position.drive_name,

            "company_name": application.job_position.company.company_name,

            "status": application.status,

            "application_date": application.application_date

        })

    return jsonify(application_list), 200



@admin_bp.route("/companies/<int:company_id>", methods=["DELETE"])
def delete_company(company_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.get(company_id)

    if company is None:
        return jsonify({"message": "Company not found"}), 404

    db.session.delete(company)

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Company removed successfully"
    }), 200




@admin_bp.route("/jobs/<int:job_id>", methods=["DELETE"])
def delete_job(job_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    job = JobPosition.query.get(job_id)

    if job is None:
        return jsonify({"message": "Job not found"}), 404

    db.session.delete(job)

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Job removed successfully"
    }), 200


@admin_bp.route("/students/activate/<int:student_id>", methods=["PUT"])
def activate_student(student_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.get(student_id)

    if student is None:
        return jsonify({"message": "Student not found"}), 404

    student.user.is_active = True

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Student activated successfully"
    }), 200


@admin_bp.route("/students/deactivate/<int:student_id>", methods=["PUT"])
def deactivate_student(student_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.get(student_id)

    if student is None:
        return jsonify({"message": "Student not found"}), 404

    student.user.is_active = False

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Student deactivated successfully"
    }), 200


@admin_bp.route("/companies/unblacklist/<int:company_id>", methods=["PUT"])
def unblacklist_company(company_id):

    if session.get("role") != "admin":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.get(company_id)

    if company is None:
        return jsonify({"message": "Company not found"}), 404

    company.is_blacklisted = False

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Company unblacklisted successfully"
    }), 200


@admin_bp.route("/jobs/approve/<int:job_id>", methods=["PUT"])
def approve_job(job_id):

    if session.get("role") != "admin":
        return jsonify({"message":"Unauthorized"}),403

    job = JobPosition.query.get(job_id)

    if job is None:
        return jsonify({"message":"Drive not found"}),404

    job.approval_status = True

    job.status = "Active"

    db.session.commit()

    cache.clear()

    return jsonify({
        "message":"Placement drive approved"
    }),200


@admin_bp.route("/jobs/reject/<int:job_id>", methods=["PUT"])
def reject_job(job_id):

    if session.get("role")!="admin":
        return jsonify({"message":"Unauthorized"}),403

    job = JobPosition.query.get(job_id)

    if job is None:
        return jsonify({"message":"Drive not found"}),404

    job.approval_status = False

    job.status = "Pending"

    db.session.commit()

    cache.clear()

    return jsonify({
        "message":"Placement drive rejected"
    }),200
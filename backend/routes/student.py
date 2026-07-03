from flask import Blueprint, jsonify, session

from models.student import Student
from models.application import Application
from models.job_position import JobPosition
from models.company import Company

from flask import Blueprint, jsonify, session, request
from models import db
from sqlalchemy import or_

from tasks import export_student_history

from cache_config import cache

student_bp = Blueprint("student", __name__)


@student_bp.route("/dashboard", methods=["GET"])
def dashboard():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    total_applications = Application.query.filter_by(
        student_id=student.id
    ).count()

    return jsonify({
        "student_name": student.full_name,
        "branch": student.branch,
        "cgpa": student.cgpa,
        "skills": student.skills,
        "total_applications": total_applications
    }), 200



@student_bp.route("/profile", methods=["PUT"])
def update_profile():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    data = request.get_json()

    student.education = data.get("education", student.education)

    student.skills = data.get("skills", student.skills)

    student.experience = data.get("experience", student.experience)

    student.resume = data.get("resume", student.resume)

    db.session.commit()

    return jsonify({
        "message": "Profile updated successfully"
    }), 200



@student_bp.route("/jobs", methods=["GET"])
@cache.cached(timeout=60)
def view_jobs():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    jobs = (
        JobPosition.query
        .join(Company)
        .filter(
            JobPosition.status == "Active",
            Company.approval_status == True
        )
        .all()
    )

    job_list = []

    for job in jobs:
        job_list.append({
            "id": job.id,
            "title": job.title,
            "description": job.description,
            "salary": job.salary,
            "skills_required": job.skills_required,
            "location": job.location,
            "company_id": job.company_id
        })

    return jsonify(job_list), 200




@student_bp.route("/jobs/search", methods=["GET"])
def search_jobs():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    keyword = request.args.get("keyword", "")

    jobs = JobPosition.query.join(Company).filter(
        JobPosition.status == "Active",
        Company.approval_status == True,
        or_(
            JobPosition.title.ilike(f"%{keyword}%"),
            JobPosition.skills_required.ilike(f"%{keyword}%"),
            Company.company_name.ilike(f"%{keyword}%")
        )
    ).all()

    job_list = []

    for job in jobs:
        job_list.append({
            "id": job.id,
            "title": job.title,
            "description": job.description,
            "salary": job.salary,
            "skills_required": job.skills_required,
            "location": job.location,
            "company_id": job.company_id
        })

    return jsonify(job_list), 200



@student_bp.route("/apply/<int:job_id>", methods=["POST"])
def apply_job(job_id):

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    job = JobPosition.query.get(job_id)

    company = Company.query.get(job.company_id)

    if not company.approval_status:
        return jsonify({
            "message": "This placement drive is not available."
        }), 403

    if job is None:
        return jsonify({
            "message": "Job not found"
        }), 404

    already_applied = Application.query.filter_by(
        student_id=student.id,
        job_position_id=job.id
    ).first()

    if already_applied:
        return jsonify({
            "message": "Already applied"
        }), 400

    application = Application(
        student_id=student.id,
        job_position_id=job.id
    )

    db.session.add(application)
    db.session.commit()

    return jsonify({
        "message": "Application submitted successfully"
    }), 201



@student_bp.route("/applications", methods=["GET"])
def my_applications():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    applications = Application.query.filter_by(
        student_id=student.id
    ).all()

    application_list = []

    for application in applications:

        application_list.append({
            "id": application.id,
            "job_position_id": application.job_position_id,
            "status": application.status,
            "application_date": application.application_date
        })

    return jsonify(application_list), 200



@student_bp.route("/export", methods=["GET"])
def export_history():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    task = export_student_history.delay(student.id)

    return jsonify({
        "message": "Export started successfully",
        "task_id": task.id
    }), 202
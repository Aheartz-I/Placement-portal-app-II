from flask import Blueprint, jsonify, session, request, send_file

from models.student import Student
from models.application import Application
from models.job_position import JobPosition
from models.company import Company
from models import db

from sqlalchemy import or_

from tasks import export_student_history
from cache_config import cache

import os
from werkzeug.utils import secure_filename
from config import Config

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
        "current_year": student.current_year,
        "phone": student.phone,
        "skills": student.skills,
        "education": student.education,
        "experience": student.experience,
        "resume": student.resume,
        "total_applications": total_applications
    }), 200



@student_bp.route("/profile", methods=["PUT"])
def update_profile():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    student.full_name = request.form.get(
        "full_name",
        student.full_name
    )

    student.branch = request.form.get(
        "branch",
        student.branch
    )

    student.cgpa = request.form.get(
        "cgpa",
        student.cgpa
    )

    student.skills = request.form.get(
        "skills",
        student.skills
    )

    resume = request.files.get("resume")

    if resume:

        filename = secure_filename(resume.filename)

        resume.save(
            os.path.join(
                Config.UPLOAD_FOLDER,
                filename
            )
        )

        student.resume = filename

    db.session.commit()

    return jsonify({
        "message": "Profile updated successfully"
    }), 200


@student_bp.route("/resume", methods=["GET"])
def download_resume():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    if not student.resume:
        return jsonify({
            "message": "Resume not uploaded"
        }), 404

    return send_file(
        os.path.join(
            Config.UPLOAD_FOLDER,
            student.resume
        ),
        as_attachment=True
    )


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
            JobPosition.approval_status == True,
            Company.approval_status == True
        )
        .all()
    )

    job_list = []

    for job in jobs:
        job_list.append({
            "id": job.id,
            "drive_name": job.drive_name,
            "title": job.title,
            "company": job.company.company_name,
            "salary": job.salary,
            "location": job.location,
            "deadline": job.application_deadline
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
            "drive_name": job.drive_name,
            "title": job.title,
            "company": job.company.company_name,
            "salary": job.salary,
            "location": job.location,
            "deadline": job.application_deadline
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

    
    if not job.approval_status:
        return jsonify({
            "message": "This placement drive has not been approved by the admin."
        }), 403


    
    if job.status != "Active":
        return jsonify({
            "message": "This placement drive is closed."
        }), 403


    
    if not company.approval_status:
        return jsonify({
            "message": "This company is not approved."
        }), 403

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

            "drive_name": application.job_position.drive_name,

            "job_title": application.job_position.title,

            "company": application.job_position.company.company_name,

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


@student_bp.route("/export/download")
def download_export():

    if session.get("role") != "student":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    filename = f"exports/student_{student.id}_history.csv"

    return send_file(
        filename,
        as_attachment=True
    )
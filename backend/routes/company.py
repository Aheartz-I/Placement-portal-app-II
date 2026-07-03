from flask import Blueprint, jsonify, session, request

from models.company import Company
from models.job_position import JobPosition
from models.application import Application

from flask import request
from models import db

from tasks import ( 
    export_company_applications, 
    generate_company_report,
    send_interview_reminders
)

from cache_config import cache

company_bp = Blueprint("company", __name__)

@company_bp.route("/dashboard", methods=["GET"])
def dashboard():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    total_jobs = JobPosition.query.filter_by(
        company_id=company.id
    ).count()

    job_ids = [
        job.id for job in JobPosition.query.filter_by(company_id=company.id).all()
    ]

    total_applications = Application.query.filter(
        Application.job_position_id.in_(job_ids)
    ).count()

    return jsonify({
        "company_name": company.company_name,
        "total_jobs": total_jobs,
        "total_applications": total_applications
    }), 200



@company_bp.route("/jobs", methods=["POST"])
def create_job():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()


    if not company.approval_status:
        return jsonify({
            "message": "Company is not approved"
        }), 403


    data = request.get_json()

    job = JobPosition(

        company_id=company.id,

        title=data.get("title"),

        description=data.get("description"),

        salary=data.get("salary"),

        skills_required=data.get("skills_required"),

        location=data.get("location"),

        status="Active"

    )

    db.session.add(job)

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Job created successfully"
    }), 201




@company_bp.route("/jobs", methods=["GET"])
@cache.cached(timeout=60)
def view_jobs():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    jobs = JobPosition.query.filter_by(
        company_id=company.id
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
            "status": job.status
        })

    return jsonify(job_list), 200



@company_bp.route("/jobs/<int:job_id>/status", methods=["PUT"])
def update_job_status(job_id):

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    job = JobPosition.query.filter_by(
        id=job_id,
        company_id=company.id
    ).first()

    if job is None:
        return jsonify({"message": "Job not found"}), 404

    data = request.get_json()

    job.status = data.get("status")

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Job status updated successfully"
    }), 200



@company_bp.route("/applications", methods=["GET"])
def view_applications():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    jobs = JobPosition.query.filter_by(company_id=company.id).all()

    job_ids = [job.id for job in jobs]

    applications = Application.query.filter(
        Application.job_position_id.in_(job_ids)
    ).all()

    application_list = []

    for application in applications:

        application_list.append({
            "application_id": application.id,
            "student_id": application.student_id,
            "job_position_id": application.job_position_id,
            "status": application.status,
            "application_date": application.application_date
        })

    return jsonify(application_list), 200




@company_bp.route("/applications/<int:application_id>", methods=["PUT"])
def update_application(application_id):

    if session.get("role") != "company":
        return jsonify({"message":"Unauthorized"}),403

    application = Application.query.get(application_id)

    if application is None:
        return jsonify({
            "message":"Application not found"
        }),404

    data = request.get_json()

    application.status = data.get("status")

    db.session.commit()

    return jsonify({
        "message":"Application updated successfully"
    }),200




@company_bp.route("/applications/<int:application_id>/status", methods=["PUT"])
def update_application_status(application_id):

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    application = Application.query.get(application_id)

    if application is None:
        return jsonify({"message": "Application not found"}), 404

    data = request.get_json()

    allowed_status = [
        "Applied",
        "Shortlisted",
        "Interview",
        "Offer",
        "Rejected",
        "Placed"
    ]

    status = data.get("status")

    if status not in allowed_status:
        return jsonify({"message": "Invalid status"}), 400

    application.status = status

    db.session.commit()

    return jsonify({
        "message": "Application status updated successfully"
    }), 200


@company_bp.route("/export", methods=["GET"])
def export_applications():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    task = export_company_applications.delay(company.id)

    return jsonify({
        "message": "Export started successfully",
        "task_id": task.id
    }), 202




@company_bp.route("/report", methods=["GET"])
def generate_report():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    task = generate_company_report.delay(company.id)

    return jsonify({
        "message": "Report generation started",
        "task_id": task.id
    }), 202




@company_bp.route("/send-reminders", methods=["POST"])
def reminders():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    task = send_interview_reminders.delay()

    return jsonify({
        "message": "Interview reminders started",
        "task_id": task.id
    }), 202
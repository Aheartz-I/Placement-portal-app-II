from flask import Blueprint, jsonify, session, request

from models.company import Company
from models.job_position import JobPosition
from models.application import Application
from models.student import Student
from models import db

from tasks import ( 
    export_company_applications, 
    generate_company_report,
    send_deadline_reminders
)

from cache_config import cache

from datetime import datetime

from flask import send_file
import os
from config import Config



company_bp = Blueprint("company", __name__)

@company_bp.route("/dashboard", methods=["GET"])
def dashboard():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    print(company)
    print(company.company_name)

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

        "industry": company.industry,

        "location": company.location,

        "website": company.website,

        "hr_contact": company.hr_contact,

        "total_jobs": total_jobs,

        "total_applications": total_applications

    }), 200



@company_bp.route("/profile", methods=["PUT"])
def update_profile():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    data = request.get_json()

    company.company_name = data.get(
        "company_name",
        company.company_name
    )

    company.industry = data.get(
        "industry",
        company.industry
    )

    company.location = data.get(
        "location",
        company.location
    )

    company.website = data.get(
        "website",
        company.website
    )

    company.hr_contact = data.get(
        "hr_contact",
        company.hr_contact
    )

    db.session.commit()

    return jsonify({
        "message": "Profile updated successfully"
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

    deadline = datetime.strptime(
        data.get("application_deadline"),
        "%Y-%m-%d"
    ).date()

    job = JobPosition(

        company_id=company.id,

        drive_name=data.get("drive_name"),

        title=data.get("title"),

        description=data.get("description"),

        eligibility_criteria=data.get("eligibility_criteria"),

        salary=data.get("salary"),

        location=data.get("location"),

        skills_required=data.get("skills_required"),

        application_deadline=deadline,

        status="Pending",

        approval_status=False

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

        application_count = Application.query.filter_by(
            job_position_id=job.id
        ).count()

        job_list.append({

            "id": job.id,

            "drive_name": job.drive_name,

            "title": job.title,

            "description": job.description,

            "eligibility_criteria": job.eligibility_criteria,

            "salary": job.salary,

            "location": job.location,

            "skills_required": job.skills_required,

            "application_deadline": job.application_deadline,

            "status": job.status,

            "approval_status": job.approval_status,

            "application_count": application_count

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



@company_bp.route("/jobs/<int:job_id>/applications", methods=["GET"])
def view_job_applications(job_id):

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
        return jsonify({
            "message": "Placement Drive not found"
        }), 404

    applications = Application.query.filter_by(
        job_position_id=job.id
    ).all()

    application_list = []

    for application in applications:

        application_list.append({

            "application_id": application.id,

            "student_id": application.student.id,

            "student_name": application.student.full_name,

            "branch": application.student.branch,

            "cgpa": application.student.cgpa,

            "skills": application.student.skills,

            "status": application.status,

            "applied_on": application.application_date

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

    task = send_deadline_reminders.delay()

    return jsonify({
        "message": "Interview reminders started",
        "task_id": task.id
    }), 202



@company_bp.route("/report/download", methods=["GET"])
def download_report():

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    company = Company.query.filter_by(
        user_id=session.get("user_id")
    ).first()

    filename = f"exports/company_{company.id}_report.html"

    if not os.path.exists(filename):
        return jsonify({"message": "Report not ready"}), 404

    return send_file(
        filename,
        as_attachment=True
    )



@company_bp.route("/jobs/close/<int:job_id>", methods=["PUT"])
def close_job(job_id):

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
        return jsonify({"message": "Placement Drive not found"}), 404

    job.status = "Closed"

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Placement Drive closed successfully"
    }), 200



@company_bp.route("/jobs/open/<int:job_id>", methods=["PUT"])
def open_job(job_id):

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
        return jsonify({
            "message": "Placement Drive not found"
        }), 404

    job.status = "Active"

    db.session.commit()

    cache.clear()

    return jsonify({
        "message": "Placement Drive reopened successfully"
    }), 200


@company_bp.route("/resume/<int:student_id>", methods=["GET"])
def download_student_resume(student_id):

    if session.get("role") != "company":
        return jsonify({"message": "Unauthorized"}), 403

    student = Student.query.get(student_id)

    print("Student ID received:", student_id)

    if student:
        print("Student Name:", student.full_name)
        print("Resume:", student.resume)

    if student is None:
        return jsonify({
            "message": "Student not found"
        }), 404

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
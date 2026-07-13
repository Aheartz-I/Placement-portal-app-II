from celery_worker import celery
import pandas as pd
import os

from celery_app import create_app
from models.student import Student
from models.company import Company
from models.application import Application
from models.job_position import JobPosition

from datetime import datetime

from flask_mail import Message
from mail import mail
from datetime import datetime, timedelta


@celery.task
def test_task():

    print("Celery task executed successfully!")

    return "Task Completed"


@celery.task
def export_student_history(student_id):

    app = create_app()

    with app.app_context():

        applications = Application.query.filter_by(
            student_id=student_id
        ).all()

        data = []

        for application in applications:

            student = Student.query.get(student_id)

            job = JobPosition.query.get(application.job_position_id)

            company = Company.query.get(job.company_id)

            data.append({

                "Student ID": student.id,

                "Company Name": company.company_name,

                "Drive Title": job.drive_name,

                "Job Title": job.title,

                "Application Status": application.status,

                "Applied On": application.application_date

            })

        df = pd.DataFrame(data)

        os.makedirs("exports", exist_ok=True)

        filename = f"exports/student_{student_id}_history.csv"

        df.to_csv(filename, index=False)

        return filename
    


@celery.task
def export_company_applications(company_id):

    app = create_app()

    with app.app_context():

        jobs = JobPosition.query.filter_by(company_id=company_id).all()

        data = []

        for job in jobs:

            applications = Application.query.filter_by(
                job_position_id=job.id
            ).all()

            for application in applications:

                student = Student.query.get(application.student_id)

                data.append({
                    "Student Name": student.full_name,
                    "Job Title": job.title,
                    "Status": application.status,
                    "Applied On": application.application_date
                })

        df = pd.DataFrame(data)

        os.makedirs("exports", exist_ok=True)

        filename = f"exports/company_{company_id}_applications.csv"

        df.to_csv(filename, index=False)

        return filename
    



@celery.task
def generate_company_report(company_id):

    app = create_app()

    with app.app_context():

        jobs = JobPosition.query.filter_by(company_id=company_id).all()

        total_jobs = len(jobs)

        total_applications = 0
        placed_students = 0

        for job in jobs:

            applications = Application.query.filter_by(
                job_position_id=job.id
            ).all()

            total_applications += len(applications)

            for application in applications:

                if application.status == "Placed":
                    placed_students += 1

        os.makedirs("exports", exist_ok=True)

        filename = f"exports/company_{company_id}_report.html"

        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Monthly Placement Activity Report</title>

            <style>

                body {{
                    font-family: Arial, sans-serif;
                    margin: 40px;
                    background: #f8f9fa;
                }}

                h1 {{
                    color: #0d6efd;
                }}

                table {{
                    border-collapse: collapse;
                    width: 60%;
                }}

                th, td {{
                    border: 1px solid #ccc;
                    padding: 12px;
                    text-align: left;
                }}

                th {{
                    background: #0d6efd;
                    color: white;
                }}

            </style>

        </head>

        <body>

        <h1>Monthly Placement Activity Report</h1>

        <p>
        Generated on:
        <b>{datetime.now().strftime("%d-%m-%Y %H:%M")}</b>
        </p>

        <table>

        <tr>
        <th>Report Item</th>
        <th>Count</th>
        </tr>

        <tr>
        <td>Placement Drives Conducted</td>
        <td>{total_jobs}</td>
        </tr>

        <tr>
        <td>Students Applied</td>
        <td>{total_applications}</td>
        </tr>

        <tr>
        <td>Students Selected</td>
        <td>{placed_students}</td>
        </tr>

        </table>

        </body>
        </html>
        """

        with open(filename, "w") as file:
            file.write(html)

        return filename
    


@celery.task
def send_deadline_reminders():

    app = create_app()

    with app.app_context():

        tomorrow = datetime.utcnow().date() + timedelta(days=1)

        jobs = JobPosition.query.filter(
            JobPosition.status == "Active",
            JobPosition.application_deadline == tomorrow
        ).all()

        print("Tomorrow:", tomorrow)
        print("Jobs found:", len(jobs))

        reminders = []

        for job in jobs:

            students = Student.query.all()

            for student in students:

                already_applied = Application.query.filter_by(
                    student_id=student.id,
                    job_position_id=job.id
                ).first()

                if already_applied:
                    print(f"{student.full_name} already applied. Skipping.")
                    continue

                print(f"Sending reminder to {student.full_name}")

                msg = Message(

                    subject="Placement Drive Deadline Reminder",

                    recipients=[student.user.email]

                )

                msg.body = f"""
                Hello {student.full_name},

                This is a reminder that the application deadline for

                Drive : {job.drive_name}

                Job : {job.title}

                Company : {job.company.company_name}

                is tomorrow ({job.application_deadline}).

                Please submit your application before the deadline.

                Placement Portal
                """

                print("Sending email to:", student.user.email)

                print("Student:", student.full_name)
                print("Email:", student.user.email)

                try:
                    mail.send(msg)
                    print("EMAIL SENT SUCCESSFULLY")
                except Exception as e:
                    print("EMAIL ERROR:", e)

                print("Email sent!")

                reminders.append(student.user.email)

        return reminders



@celery.task
def generate_admin_monthly_report():

    app = create_app()

    with app.app_context():

        from models.job_position import JobPosition
        from models.application import Application
        from models.user import User

        total_drives = JobPosition.query.count()

        total_applications = Application.query.count()

        selected_students = Application.query.filter_by(
            status="Placed"
        ).count()

        html = f"""
        <html>

        <head>
            <title>Monthly Placement Report</title>
        </head>

        <body>

            <h1>Monthly Placement Activity Report</h1>

            <hr>

            <h3>Total Placement Drives : {total_drives}</h3>

            <h3>Total Applications : {total_applications}</h3>

            <h3>Students Selected : {selected_students}</h3>

            <hr>

            <p>
                This report was generated automatically by the Placement Portal.
            </p>

        </body>

        </html>
        """

        admin = User.query.filter_by(
            role="admin"
        ).first()

        if admin:

            msg = Message(

                subject="Monthly Placement Activity Report",

                recipients=[admin.email]

            )

            msg.html = html

            mail.send(msg)

            print("Monthly report sent to:", admin.email)

        return "Report Sent"
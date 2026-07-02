from celery_worker import celery
import pandas as pd
import os

from celery_app import create_app
from models.student import Student
from models.company import Company
from models.application import Application
from models.job_position import JobPosition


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

            job = JobPosition.query.get(application.job_position_id)

            data.append({
                "Job Title": job.title,
                "Status": application.status,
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
        <html>
        <head>
            <title>Placement Report</title>
        </head>
        <body>
            <h1>Placement Report</h1>

            <p><b>Total Jobs Posted:</b> {total_jobs}</p>

            <p><b>Total Applications:</b> {total_applications}</p>

            <p><b>Placed Students:</b> {placed_students}</p>

        </body>
        </html>
        """

        with open(filename, "w") as file:
            file.write(html)

        return filename
    



@celery.task
def send_interview_reminders():

    app = create_app()

    with app.app_context():

        applications = Application.query.filter_by(
            status="Interview"
        ).all()

        reminders = []

        for application in applications:

            student = Student.query.get(application.student_id)

            job = JobPosition.query.get(application.job_position_id)

            reminders.append({
                "student": student.full_name,
                "job": job.title,
                "message": f"Reminder sent to {student.full_name} for interview: {job.title}"
            })

            print(
                f"Reminder sent to {student.full_name} for interview: {job.title}"
            )

        return reminders
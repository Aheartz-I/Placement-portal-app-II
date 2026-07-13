from celery.schedules import crontab

broker_url = "redis://localhost:6379/0"

result_backend = "redis://localhost:6379/0"

task_serializer = "json"

result_serializer = "json"

accept_content = ["json"]

timezone = "Asia/Kolkata"

enable_utc = False

beat_schedule = {

    "daily-deadline-reminders": {

        "task": "tasks.send_deadline_reminders",

         "schedule": crontab(hour=9, minute=0)

    },

    "monthly-admin-report": {

        "task": "tasks.generate_admin_monthly_report",

        "schedule": crontab(day_of_month=1, hour=9, minute=0),

    }

}
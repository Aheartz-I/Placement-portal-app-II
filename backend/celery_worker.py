from celery import Celery

celery = Celery("placement_portal")

celery.config_from_object("celeryconfig")

import tasks
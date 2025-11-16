from celery import Celery
from app.core.config import REDIS_URL

celery_app = Celery(
    "worker",
    broker=REDIS_URL,
    backend=REDIS_URL
)

# Auto-discover tasks
celery_app.autodiscover_tasks()
from celery import Celery

from src.settings.settings import settings

celery_app = Celery(
    "fastapi_p1",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=["src.tasks"]
)
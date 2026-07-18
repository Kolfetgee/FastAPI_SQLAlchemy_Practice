from celery import Celery


celery_app = Celery(
    "fastapi_p1",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/1",
    include=["src.tasks"]
)
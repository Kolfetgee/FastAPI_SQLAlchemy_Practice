from src.celery_app import celery_app


@celery_app.task
def test_task(number: int) -> int:
    return number * 2
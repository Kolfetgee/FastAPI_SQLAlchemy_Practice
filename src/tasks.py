import time

from src.celery_app import celery_app


MESSAGE_TEXT = "Email sent successfully"

@celery_app.task
def send_email(email: str) -> str:
    time.sleep(3)

    result = f"{MESSAGE_TEXT}: {email}"
    print(result)

    return result
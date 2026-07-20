from fastapi import APIRouter

from src.apps.email.schemas import (
    SendEmailRequest,
    SendEmailResponse,
    TaskStatusResponse,
)
from src.celery_app import celery_app
from src.tasks import send_email


email_router = APIRouter(tags=["Email"])


@email_router.post("/send-email", response_model=SendEmailResponse)
async def create_email_task(
    request: SendEmailRequest,
) -> SendEmailResponse:
    task = send_email.delay(str(request.email))

    return SendEmailResponse(
        message="Email task started",
        task_id=task.id,
    )


@email_router.get(
    "/status/{task_id}",
    response_model=TaskStatusResponse,
)
async def get_task_status(task_id: str) -> TaskStatusResponse:
    task = celery_app.AsyncResult(task_id)

    result = task.result if task.successful() else None

    return TaskStatusResponse(
        task_id=task_id,
        status=task.status,
        result=result,
    )
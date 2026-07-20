from typing import Any

from pydantic import BaseModel, EmailStr


class SendEmailRequest(BaseModel):
    email: EmailStr


class SendEmailResponse(BaseModel):
    message: str
    task_id: str


class TaskStatusResponse(BaseModel):
    task_id: str
    status: str
    result: Any | None = None
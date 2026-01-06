from pydantic import BaseModel, EmailStr
from typing import Optional

class SalesEmailRequest(BaseModel):
    message: str
    name_employee: str
    company_name: str = "ComplAI"
    phone_number: Optional[str] = None
    sender_email: Optional[str] = None
    to_email: EmailStr
    dry_run: bool = False  # default: envia de verdade

class SalesEmailResponse(BaseModel):
    task_id: Optional[str] = None
    status: str
    result: Optional[str] = None

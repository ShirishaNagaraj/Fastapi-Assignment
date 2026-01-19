from pydantic import BaseModel
from typing import Any, Optional


class ApiResponse(BaseModel):
    status: bool
    message: str
    data: Optional[Any] = None

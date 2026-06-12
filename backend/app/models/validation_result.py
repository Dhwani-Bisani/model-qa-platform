from pydantic import BaseModel
from typing import Literal


class ValidationResult(BaseModel):
    status: Literal["pass", "fail", "warning"]
    room_name: str
    rule_name: str
    message: str
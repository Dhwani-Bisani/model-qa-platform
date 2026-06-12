from pydantic import BaseModel
from typing import Optional

class IfcRoom(BaseModel):
    id: str
    name: str
    level: Optional[str] = None
    area: Optional[float] = None

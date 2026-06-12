from pydantic import BaseModel
from typing import Optional

class RhinoRoom(BaseModel):
    id: str
    name: str
    type: Optional[str] = None 
    level: Optional[str] = None
    area_m2: Optional[float] = None
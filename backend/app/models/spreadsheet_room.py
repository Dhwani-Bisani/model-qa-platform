from pydantic import BaseModel
from typing import Optional

class SpreadsheetRoom(BaseModel):
    room_id: str
    room_name: str
    level: Optional[str] = None
    target_area_m2: Optional[float] = None
    department: Optional[str] = None
    notes: Optional[str] = None
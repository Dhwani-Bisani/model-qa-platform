from pydantic import BaseModel
from typing import Optional, Literal

class CanonicalRoom(BaseModel):
    match_key: str
    id_ifc: Optional[str] = None
    id_rhino: Optional[str] = None
    id_spreadsheet: Optional[str] = None
    name: str
    level: Optional[str] = None
    area: Optional[float]
    source: Literal["ifc", "rhino", "spreadsheet"]
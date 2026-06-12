from pydantic import BaseModel
from typing import Optional, Literal

class CanonicalRoom(BaseModel):
    match_key: str
    id_ifc: Optional[str]
    id_rhino: Optional[str]
    id_spreadsheet: Optional[str]
    name: str
    level: Optional[str]
    area: Optional[float]
    source: Literal["ifc", "rhino", "spreadsheet"]
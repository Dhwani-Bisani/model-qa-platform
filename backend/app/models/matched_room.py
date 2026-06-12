from pydantic import BaseModel
from app.models.canonical import CanonicalRoom
# from typing import Optional
# from app.models.ifc_room import IfcRoom
# from app.models.rhino_room import RhinoRoom
# from app.models.spreadsheet_room import SpreadsheetRoom



# class MatchedRoom(BaseModel):
#     ifc_room: Optional[IfcRoom] = None
#     rhino_room: Optional[RhinoRoom] = None
#     spreadsheet_room: Optional[SpreadsheetRoom] = None

class MatchedRoom(BaseModel):
    name: str
    canonical_rooms: list[CanonicalRoom]
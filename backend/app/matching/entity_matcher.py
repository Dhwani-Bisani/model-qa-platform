from collections import defaultdict
from pathlib import Path
from app.models.matched_room import MatchedRoom
from app.parsers.ifc_parser import parse_ifc, to_canonical as ifc_to_canonical
from app.parsers.rhino_parser import parse_rhino, to_canonical as rhino_to_canonical
from app.parsers.spreadsheet_parser import parse_spreadsheet, to_canonical  as spreadsheet_to_canonical


BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

def match_rooms(spreadsheet_rooms, rhino_rooms, ifc_rooms):
    all_rooms = spreadsheet_rooms + rhino_rooms + ifc_rooms
    groups = defaultdict(list)
    for room in all_rooms:
        groups[room.match_key].append(room)
    matched_rooms = []
    for match_key,rooms in groups.items():
        matched_room = MatchedRoom(
        name = rooms[0].name,
        canonical_rooms = rooms,
        )
        matched_rooms.append(matched_room)
    return matched_rooms




if __name__ == "__main__":
    spreadsheet_rooms =[spreadsheet_to_canonical(room) for room in parse_spreadsheet(BASE_DIR / "data" / "raw" / "room_schedule.csv")]
    rhino_rooms =[rhino_to_canonical(room) for room in parse_rhino(BASE_DIR / "data" / "raw" / "rhino_model.json")]
    ifc_rooms =[ifc_to_canonical(room) for room in parse_ifc(BASE_DIR / "data" / "raw" / "Building-Architecture.ifc")]
    for room in match_rooms(spreadsheet_rooms, rhino_rooms, ifc_rooms):
        print(room)


    


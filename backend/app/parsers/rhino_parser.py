import json
from pathlib import Path
from app.models.rhino_room import RhinoRoom
from app.models.canonical import CanonicalRoom



BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

def parse_rhino(file_path):
    with open (file_path) as f:
        data = json.load(f)
        rooms = []
        for item in data["objects"]:
            room = RhinoRoom(**item)
            rooms.append(room)
    return rooms


def to_canonical(room:RhinoRoom) -> CanonicalRoom:
    return CanonicalRoom(
    match_key = room.name.strip().lower(),
    id_spreadsheet = None,
    id_ifc = None,
    id_rhino = room.id,
    name = room.name,
    level = room.level,
    area = room.area_m2,
    source = "rhino"
    )


if __name__ == "__main__":
    rooms = parse_rhino(BASE_DIR / "data" / "raw" / "rhino_model.json")
    for room in rooms:
        canonical = to_canonical(room)
        print(canonical)
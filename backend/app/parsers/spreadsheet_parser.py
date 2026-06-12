import csv
from pathlib import Path
from app.models.spreadsheet_room import SpreadsheetRoom
from app.models.canonical import CanonicalRoom


BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
# file_path = BASE_DIR / "data" / "raw" / "room_schedule.csv"


def parse_spreadsheet(file_path):
    with open(file_path, newline="") as f:
        reader = csv.DictReader(f)
        rooms = []
        for row in reader:
            row = {k: v if v != "" else None for k,v in row.items()} # converts empty cell to None
            room = SpreadsheetRoom(
                room_id=row["room_id"],
                room_name=row["room_name"],
                level=row["level"],
                target_area_m2=row["target_area_m2"],
                department=row["department"],
                notes=row["notes"],
            )
            rooms.append(room)
        return rooms

def to_canonical(room:SpreadsheetRoom) -> CanonicalRoom:
    return CanonicalRoom(
    match_key = room.room_name.strip().lower(),
    id_spreadsheet = room.room_id,
    id_ifc = None,
    id_rhino = None,
    name = room.room_name,
    level = room.level,
    area = room.target_area_m2,
    source = "spreadsheet"
    )


if __name__ == "__main__":
    rooms = parse_spreadsheet(BASE_DIR / "data" / "raw" / "room_schedule.csv")
    for room in rooms:
        canonical = to_canonical(room)
        print(canonical)

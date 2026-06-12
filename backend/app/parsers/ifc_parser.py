import ifcopenshell 
import ifcopenshell.util.element
from pathlib import Path
from app.models.ifc_room import IfcRoom
from app.models.canonical import CanonicalRoom


BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

def get_storey_for_space(ifc, target_space):
    agg_rels = ifc.by_type("IfcRelAggregates")
    for rel in agg_rels:
        if target_space in rel.RelatedObjects and rel.RelatingObject.is_a() == "IfcBuildingStorey":
            return rel.RelatingObject.Name
    containment_rels = ifc.by_type("IfcRelContainedInSpatialStructure")
    for rel in containment_rels:
        if target_space in rel.RelatedElements and rel.RelatingStructure.is_a() == "IfcBuildingStorey":
            return rel.RelatingStructure.Name
        

def get_area_for_space(space):
    qto_sets = ifcopenshell.util.element.get_psets(space, qtos_only=True)
    if "Qto_SpaceBaseQuantities" in qto_sets:
        qto = qto_sets["Qto_SpaceBaseQuantities"]
    elif "BaseQuantities" in qto_sets:
        qto = qto_sets["BaseQuantities"]
    else:
        return None
    
    if "NetFloorArea" in qto:
        return qto["NetFloorArea"]
    elif "GrossFloorArea" in qto:
        return qto["GrossFloorArea"]
    else:
        return None
    

def parse_ifc(file_path):
    ifc = ifcopenshell.open(str(file_path))
    spaces = ifc.by_type("IfcSpace")
    rooms = []
    for space in spaces:
        room = IfcRoom(
            id = space.GlobalId,
            name = space.LongName or space.Name,
            level = get_storey_for_space(ifc, space),
            area = get_area_for_space(space),
        )
        rooms.append(room)
    return rooms


def to_canonical(room:IfcRoom) -> CanonicalRoom:
    return CanonicalRoom(
    match_key = room.name.strip().lower(),
    id_spreadsheet = None,
    id_ifc = room.id,
    id_rhino = None,
    name = room.name,
    level = room.level,
    area = room.area,
    source = "ifc"
    )


if __name__ == "__main__":
    rooms = parse_ifc(BASE_DIR / "data" / "raw" / "Building-Architecture.ifc")
    for room in rooms:
        canonical = to_canonical(room)
        print(canonical)
import ifcopenshell
from pathlib import Path


# __file__ is the path of this script, wherever it lives
THIS_FILE = Path(__file__).resolve()
DATA_PATH = THIS_FILE.parents[2] / "data" / "raw" / "Building-Architecture.ifc"

print(f"Looking for IFC at: {DATA_PATH}")  # useful debug line

ifc = ifcopenshell.open(str(DATA_PATH))


# what entity types exist in the ifc file
print(ifc.wrapped_data.types())

# get all spaces
spaces = ifc.by_type("IfcSpace")
print(len(spaces))


s = spaces[0]
print (dir(s))

for s in spaces:
    print (spaces.index(s))
    print (s.get_info())
    print (s.Name)
    print (s.LongName)
    print (s.GlobalId)
    # print (s.Level)
    # print (s.Area)

rels = ifc.by_type("IfcRelContainedInSpatialStructure")
print (f"Total containment relationships: {len(rels)}")

for rel in rels:
    print (rel.get_info())

# IfcRelReferencedInSpatialStructure is sometimes used instead
refs = ifc.by_type("IfcRelReferencedInSpatialStructure")
print(f"IfcRelReferencedInSpatialStructure count: {len(refs)}")

# Also check aggregation - storeys sometimes aggregate spaces
aggs = ifc.by_type("IfcRelAggregates")
print(f"IfcRelAggregates count: {len(aggs)}")
for rel in aggs:
    print(f"  Relating: {rel.RelatingObject.is_a()} - {rel.RelatingObject.Name}")
    for obj in rel.RelatedObjects:
        print(f"    Related: {obj.is_a()} - {obj.Name}")



def get_storey_for_space(ifc, target_space):
    aggs = ifc.by_type("IfcRelAggregates")
    for rel in aggs:
        # if rel.RelatingObject.is_a() == "IfcBuildingStorey" and {obj.Name} == target_space:
        #     return rel.RelatingObject.Name
        # else:
        #     pass

        if target_space in  rel.RelatedObjects:
            return rel.RelatingObject.Name


for space in spaces:
    storey = get_storey_for_space (ifc, space)
    print(f"{space.Name} -> {storey}")

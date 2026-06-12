## model-qa-platform — Session Notes

### Session 1
- Explored IFC file using ifcopenshell
- Discovered spaces linked to storeys via IfcRelAggregates (not IfcRelContainedInSpatialStructure)
- Wrote get_storey_for_space() in explore_ifc.py
- Agreed build order: models → parsers → matcher → rules → API → UI

### Session 2
- Wrote four Pydantic models: IfcRoom, RhinoRoom, SpreadsheetRoom, MatchedRoom
- Architecture decision: three source models + MatchedRoom, not a single canonical model
- spreadsheet_parser.py working — returns list[SpreadsheetRoom] from CSV
- IFC file is SketchUp export

### Next
- rhino_parser.py
- ifc_parser.py (needs get_storey_for_space)
- entity_matcher.py
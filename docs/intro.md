## Project: model-qa-platform — Session 1 Summary

### Who I am
Computational designer, 4 years at Bryden Wood. Transitioning 
to product-focused AEC tech companies (Hypar, Speckle, Forma etc). 
Building this as a portfolio project for software dev job applications.
Want this to be a learning exercise, not just copy-paste code.

### What the project is
A lightweight AEC data validation app that compares building 
information across three source formats and flags inconsistencies.

Three sources:
- Rhino JSON → concept/design geometry
- IFC → BIM exchange / consultant model
- Spreadsheet/CSV → client brief / room schedule

Pipeline:
1. Ingest all three sources
2. Map into a canonical internal schema
3. Match records across sources (entity matching)
4. Run validation rules
5. Surface issues in a review UI

### Stack
- Backend: Python, FastAPI, ifcopenshell, pandas, pydantic, openpyxl
- Frontend: React + TypeScript (not started yet)

### Repo structure
MODEL-QA-PLATFORM/
├── backend/
│   ├── app/
│   │   ├── api/          ← empty
│   │   ├── matching/     ← empty
│   │   ├── models/       ← empty
│   │   ├── parsers/      ← empty
│   │   ├── rules/        ← empty
│   │   ├── services/     ← empty
│   │   └── main.py       ← FastAPI app, health + dashboard routes
│   ├── scripts/
│   │   └── explore_ifc.py ← exploration script from session 1
│   ├── tests/            ← empty
│   ├── venv/
│   └── requirements.txt
├── data/
│   ├── raw/
│   │   ├── Building-Architecture.ifc  ← 2 spaces, 1 storey, no area quantities
│   │   ├── rhino_model.json           ← 3 rooms, manually created
│   │   └── room_schedule.csv          ← 4 rooms, manually created
│   └── processed/
├── docs/
│   ├── architecture.md
│   └── schema.md
├── frontend/             ← empty
├── .gitignore
└── README.md

### Sample data
Three files designed with intentional inconsistencies to trigger 
validation rules:

IFC (Building-Architecture.ifc):
- 2 spaces: "living room", "entry hall"
- 1 storey: "00 groundfloor"
- No area quantities stored

rhino_model.json:
- 3 rooms: "Living Room", "Entry Hall", "Kitchen"
- Level called "Ground Floor" (vs IFC "00 groundfloor")
- Has area_m2 values

room_schedule.csv:
- 4 rooms: Living Room, Entry Hall, Kitchen, Utility Room
- Level called "Ground Floor"
- Has target_area_m2 and department columns
- "Utility Room" exists only in spreadsheet

Intentional inconsistencies baked in:
- "Living Room" vs "living room" → name mismatch rule
- "Ground Floor" vs "00 groundfloor" → level normalisation needed
- Kitchen: in Rhino + CSV, missing from IFC → orphan rule
- Utility Room: only in CSV → orphan in brief rule
- IFC has no area → area missing rule
- Area values differ across sources → area mismatch rule

### Key IFC discovery from session 1
Explored the IFC file using ifcopenshell. Found that spaces are 
linked to their storey via IfcRelAggregates, NOT 
IfcRelContainedInSpatialStructure (which is the more common pattern).
This means the parser needs to check both relationship types.

IfcRelAggregates structure:
- rel.RelatingObject → the storey (IfcBuildingStorey)
- rel.RelatedObjects → list of spaces contained in it

### Where we stopped — next task
Write this function in explore_ifc.py first (before putting 
it in the parser):

def get_storey_for_space(ifc, target_space):
    # loop through IfcRelAggregates
    # check if target_space is in rel.RelatedObjects
    # if yes, return rel.RelatingObject.Name
    # if nothing found, return None
    pass

Expected output when tested:
  living room → 00 groundfloor
  entry hall → 00 groundfloor

### Build order agreed
1. models/canonical.py → Pydantic schema
2. parsers/ifc_parser.py
3. parsers/spreadsheet_parser.py
4. parsers/rhino_parser.py
5. matching/entity_matcher.py  ← hardest part
6. rules/ → 6-8 validation rules
7. FastAPI endpoints
8. React UI

### Learning approach
Understand before implement. Explore data first, write rough 
versions, then refine together. Claude acts as senior dev 
pairing partner — not code dispenser. Ask "how should I think 
about X" before "give me the code for X".




## Project: model-qa-platform — Session 2 Summary

### Progress this session

#### Models written
- `app/models/spreadsheet_room.py` — SpreadsheetRoom pydantic model
- `app/models/rhino_room.py` — RhinoRoom pydantic model
- `app/models/ifc_room.py` — IfcRoom pydantic model
- `app/models/matched_room.py` — MatchedRoom holding optional refs to all three source models

#### Parsers
- `app/parsers/spreadsheet_parser.py` — working, returns list[SpreadsheetRoom] from CSV

#### Schema documented
- `docs/schema.md` updated with fields per source including types and notes

#### Infrastructure
- Fixed PowerShell execution policy to allow venv activation
- Confirmed all models import cleanly via scripts/test_imports.py
- IFC file confirmed exported from SketchUp

### Architecture decisions made
- Three separate source models + MatchedRoom, not a single canonical model
- Source models capture data as each source sees it, MatchedRoom brings them together after matching
- Parsers take file_path as parameter, don't hardcode paths
- Fixed CSV schema for now, column mapping UI noted as future improvement

### Next session
1. `rhino_parser.py`
2. `ifc_parser.py` — hardest, needs get_storey_for_space() from session 1
3. `matching/entity_matcher.py`




## Project: model-qa-platform — Session 3 Summary

### Progress this session

#### Parsers completed
- `app/parsers/spreadsheet_parser.py` — refactored from pandas to csv module, fixed NaN → empty string → None issue using dict comprehension, removed dead module-level file_path variable
- `app/parsers/rhino_parser.py` — written from scratch, uses json.load + ** unpacking into RhinoRoom
- `app/parsers/ifc_parser.py` — written from scratch, all three parsers now working

#### IFC parser details
- `get_storey_for_space(ifc, space)` — checks both IfcRelAggregates (SketchUp) and IfcRelContainedInSpatialStructure (Revit standard), with is_a() guard on IfcBuildingStorey
- `get_area_for_space(space)` — uses ifcopenshell.util.element.get_psets(qtos_only=True), checks Qto_SpaceBaseQuantities then BaseQuantities, prefers NetFloorArea over GrossFloorArea
- Name handling: prefers LongName over Name (Revit exports room name to LongName)
- Uses GlobalId as room id

### Architecture decision reversed
- Reverted session 2 decision: MatchedRoom holding three optional source refs → replaced with canonical model approach
- Reason: rules engine would need source-specific field names in every rule (target_area_m2 vs area_m2 vs area), canonical eliminates this complexity
- `models/canonical.py` written — CanonicalRoom with match_key, id_ifc, id_rhino, id_spreadsheet, name, level, area, source

### Key concepts learned this session
- csv.DictReader vs pandas — pandas overkill for simple row mapping, DictReader gives empty strings not NaN
- `**item` dictionary unpacking into Pydantic models
- `Literal` type for constraining field to specific string values
- IFC property sets vs direct attributes — area not a direct attribute, lives in Qto_SpaceBaseQuantities
- IfcRelAggregates (SketchUp non-standard) vs IfcRelContainedInSpatialStructure (Revit standard)
- `or` in Python if conditions is not the same as checking membership in a collection

### Next session
1. Add `to_canonical()` function to each parser
2. Update `matched_room.py` to hold `list[CanonicalRoom]` instead of three optional source refs
3. Write `matching/entity_matcher.py` — groups CanonicalRoom objects by match_key, produces one MatchedRoom per unique room
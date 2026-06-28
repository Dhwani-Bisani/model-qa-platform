from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import tempfile
import os
from app.parsers.spreadsheet_parser import parse_spreadsheet, to_canonical as spreadsheet_to_canonical
from app.parsers.rhino_parser import parse_rhino, to_canonical as rhino_to_canonical
from app.parsers.ifc_parser import parse_ifc, to_canonical as ifc_to_canonical
from app.matching.entity_matcher import match_rooms
from app.rules.rules_engine import run_all_rules

app = FastAPI(title="Model QA Platform")
app.add_middleware(
      CORSMiddleware,
      allow_origins=["http://localhost:5173"],
      allow_methods=["*"],
      allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}


# @app.get("/dashboard")
# def dashboard():
#     return {"data": {"name": "DB", "dob": "1996"}}

@app.post("/validate")
async def validate(
    spreadsheet:UploadFile = File(...),
    rhino: UploadFile = File(...),
    ifc: UploadFile = File(...)
):
    # receive 3 uploaded files (spreadsheet, rhino, ifc)
    spreadsheet_contents = await spreadsheet.read()
    rhino_contents = await rhino.read()
    ifc_contents = await ifc.read()

    # save each to a temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
        tmp.write(spreadsheet_contents)
        spreadsheet_path = tmp.name

    with tempfile.NamedTemporaryFile(delete=False, suffix=".json") as tmp:
        tmp.write(rhino_contents)
        rhino_path = tmp.name
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".ifc") as tmp:
        tmp.write(ifc_contents)
        ifc_path = tmp.name

    
    # run 3 parsers
    spreadsheet_rooms =[spreadsheet_to_canonical(room) for room in parse_spreadsheet(spreadsheet_path)]
    rhino_rooms =[rhino_to_canonical(room) for room in parse_rhino(rhino_path)]
    ifc_rooms =[ifc_to_canonical(room) for room in parse_ifc(ifc_path)]

    results = []
    for room in match_rooms(spreadsheet_rooms, rhino_rooms, ifc_rooms):
        results.extend(run_all_rules(room))

    os.unlink(spreadsheet_path)
    os.unlink(rhino_path)
    os.unlink(ifc_path)

    return results




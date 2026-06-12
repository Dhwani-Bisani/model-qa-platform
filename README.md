# model-qa-platform
A lightweight AEC data validation tool that compares building information across three source formats and flags inconsistencies.

## What it does
1. ingests files from three sources
    - **Rhino JSON** - concept geometry
    - **IFC** - BIM model
    - **Spreadsheet** - client brief / room schedules
2. maps information into a normalised internal schema
3. matches records across sources
4. runs validation rules
5. surfaces issues in a review UI

Flags: area mismatches, missing room across sources, level inconsistencies, name casing differences

## Stack
- Python, FastAPI, Pydantic, ifcopenshell, pandas
- React + Typescript (in progress)

## Project status
- [x] data models + canonical schema
- [x] parsers for all three sources
- [x] entity matcher
- [x] rules engine (6 validation rules)
- [ ] fastAPI end points
- [ ] React UI

## Running the backend
```bash
cd backend
python -m venv venv && venv\Scripts\activate
pip install -r reuirements.txt
python -m app.matching.entity_matcher   # run full pipeline
```

**TODO:**  currently expects fixed schema, column mapping planned
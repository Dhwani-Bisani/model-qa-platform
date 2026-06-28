# Model QA Platform

In architecture projects, different teams work in different tools like Rhino for design, IFC for BIM exchange, spreadsheets for the client brief. Metadata drifts and gets lost in translation: room names change, areas diverge, spaces go missing across models without anyone noticing.

This is a lightweight tool that ingests all three sources, matches rooms across them, and flags inconsistencies - giving teams a single view of where their models disagree.

## Screenshot

![Model QA Platform UI](docs/screenshot1.png)

## What it does

1. Ingests files from three sources
    - **Rhino JSON** - concept geometry
    - **IFC** - BIM model
    - **Spreadsheet** - client brief / room schedule
2. Maps information into a normalised internal schema
3. Matches records across sources
4. Runs validation rules
5. Surfaces issues in a review UI

Flags: area mismatches, missing rooms across sources, level inconsistencies, name casing differences

## Stack

- **Python** - FastAPI, Pydantic, pandas, ifcopenshell
- **Streamlit** - frontend UI
- **pytest** - rules engine tests

## How to run

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Then open `http://localhost:8501` and upload the three sample files from `data/raw/`.

## Project status

- [x] Data models and canonical schema
- [x] Parsers for all three sources (CSV, JSON, IFC)
- [x] Entity matcher
- [x] Rules engine (6 validation rules)
- [x] FastAPI endpoint (`POST /validate`)
- [x] Streamlit frontend
- [x] pytest tests

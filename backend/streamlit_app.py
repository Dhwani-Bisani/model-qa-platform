import streamlit as st
import pandas as pd
import tempfile
import os
from app.parsers.spreadsheet_parser import parse_spreadsheet, to_canonical as spreadsheet_to_canonical
from app.parsers.rhino_parser import parse_rhino, to_canonical as rhino_to_canonical
from app.parsers.ifc_parser import parse_ifc, to_canonical as ifc_to_canonical
from app.matching.entity_matcher import match_rooms
from app.rules.rules_engine import run_all_rules



def color_status(val):
    if val == "pass":
        return "background-color: #d4edda"
    elif val == "warning":
        return "background-color: #fff3cd"
    elif val == "fail":
        return "background-color: #f8d7da"
    return ""

st.title("Model QA Platform")

spreadsheet = st.file_uploader("Spreadsheet (CSV)")
rhino = st.file_uploader("Rhino (JSON)")
ifc = st.file_uploader("IFC")

if st.button("Submit"):
    # receive 3 uploaded files (spreadsheet, rhino, ifc)
    if spreadsheet and rhino and ifc:
        spreadsheet_contents = spreadsheet.read()
        rhino_contents = rhino.read()
        ifc_contents = ifc.read()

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

        
        pass_count = 0
        warning_count = 0
        fail_count = 0

        for result in results:
            if result.status == "pass":
                pass_count += 1
            elif result.status == "warning":
                warning_count += 1
            elif result.status == "fail":
                fail_count += 1
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Pass", pass_count)
        col2.metric("Warning", warning_count)
        col3.metric("Fail", fail_count)
        # st.write(results)
        
        st.subheader("Results")

        rows = [{key:value for key, value in result.dict().items() if key != "rule_name"} for result in results]
        df = pd.DataFrame(rows)
        df = df. rename(columns={"room_name": "Room", "status": "Status", "message": "Description"})
        styled_df = df.style.map(color_status, subset=["Status"])
        st.dataframe(styled_df, hide_index = True)

        #csv export
        csv = df.to_csv(index=False)
        st.download_button("Download Results", csv, "results.csv", "text/csv")

        os.unlink(spreadsheet_path)
        os.unlink(rhino_path)
        os.unlink(ifc_path)


    else:
        st.error("Please upload all three files before submitting")
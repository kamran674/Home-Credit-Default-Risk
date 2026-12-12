"""Notebook Viewer Dashboard: upload an .ipynb file and inspect its cells and outputs."""
import base64
import io
import json
from pathlib import Path

import nbformat
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Data Science Notebook Dashboard", page_icon="📊", layout="wide")
st.title("Home Credit — Notebook Dashboard")
st.caption("Upload a Jupyter notebook (.ipynb) to view its narrative, code, tables, charts, and execution outputs.")

uploaded = st.file_uploader("Choose a Jupyter notebook", type=["ipynb"])
if uploaded is None:
    st.info("Upload `Home_Credit_Default_Risk_Project.ipynb` to display the notebook cell-by-cell.")
    st.markdown("**Supported content:** Markdown, Python code, text output, tables, PNG/JPEG plots, and error traces.")
    st.stop()

try:
    notebook = nbformat.reads(uploaded.getvalue().decode("utf-8"), as_version=4)
except Exception as exc:
    st.error(f"Could not read this notebook: {exc}")
    st.stop()

cells = notebook.cells
code_cells = sum(c.cell_type == "code" for c in cells)
markdown_cells = sum(c.cell_type == "markdown" for c in cells)
executed_cells = sum(c.cell_type == "code" and c.get("execution_count") is not None for c in cells)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total cells", len(cells))
col2.metric("Markdown cells", markdown_cells)
col3.metric("Code cells", code_cells)
col4.metric("Executed code cells", executed_cells)
st.divider()

show_code = st.toggle("Show Python source", value=True)
for i, cell in enumerate(cells, start=1):
    kind = "Markdown" if cell.cell_type == "markdown" else f"Code · In [{cell.get('execution_count') if cell.get('execution_count') is not None else ' '} ]"
    with st.expander(f"Cell {i} — {kind}", expanded=(i == 1)):
        if cell.cell_type == "markdown":
            st.markdown(cell.source)
            continue
        if show_code:
            st.code(cell.source, language="python")
        for output in cell.get("outputs", []):
            output_type = output.output_type
            if output_type == "stream":
                st.text(output.text)
            elif output_type == "error":
                st.error("\n".join(output.get("traceback", [])) or f"{output.get('ename')}: {output.get('evalue')}")
            elif output_type in ("display_data", "execute_result"):
                data = output.get("data", {})
                if "image/png" in data:
                    st.image(base64.b64decode(data["image/png"]))
                elif "image/jpeg" in data:
                    st.image(base64.b64decode(data["image/jpeg"]))
                if "text/markdown" in data:
                    st.markdown(data["text/markdown"])
                if "text/plain" in data:
                    plain = data["text/plain"]
                    if isinstance(plain, list):
                        plain = "".join(plain)
                    st.text(plain)

st.divider()
st.caption("This viewer displays saved notebook outputs. It does not execute uploaded code. Run the notebook in Jupyter first to populate its charts, tables, and metrics.")

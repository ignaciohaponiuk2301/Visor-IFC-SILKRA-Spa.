from __future__ import annotations

import base64
import gzip
import json
from pathlib import Path
from typing import Any

import streamlit as st

from server import IFC_FILE, XLSX_FILE, load_budget_data, load_uploaded_model_codes


ROOT = Path(__file__).resolve().parent
INDEX_FILE = ROOT / "index.html"
STREAMLIT_DATA_MARKER = '<script id="streamlit-data" type="application/json">{}</script>'

st.set_page_config(
    page_title="Visor IFC · Partidas y materiales",
    layout="wide",
)


@st.cache_data(show_spinner=False)
def get_budget_data() -> dict[str, Any]:
    return load_budget_data()


def prepare_ifc_data(content: bytes) -> tuple[str, dict[str, Any]]:
    compressed_model = gzip.compress(content, compresslevel=6, mtime=0)
    model_base64 = base64.b64encode(compressed_model).decode("ascii")
    model_codes = load_uploaded_model_codes(content)
    return model_base64, model_codes


@st.cache_data(show_spinner=False)
def prepare_default_ifc_data() -> tuple[str, dict[str, Any]]:
    return prepare_ifc_data(IFC_FILE.read_bytes())


def safe_json_for_script(data: dict[str, Any]) -> str:
    return (
        json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        .replace("&", "\\u0026")
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
    )


required_files = (IFC_FILE, XLSX_FILE, INDEX_FILE)
missing_files = [path.name for path in required_files if not path.is_file()]
if missing_files:
    st.error(
        "Faltan archivos necesarios en el repositorio: "
        + ", ".join(missing_files)
        + ". Súbelos junto a streamlit_app.py."
    )
    st.stop()

st.title("Visor IFC · Partidas y materiales")
st.caption("Selecciona una partida o un elemento para consultar sus asociaciones y materiales.")

with st.expander("Usar otro modelo IFC", expanded=False):
    uploaded_ifc = st.file_uploader(
        "Carga un IFC para esta sesión",
        type=["ifc"],
        help="El archivo se procesa en el servidor de Streamlit y no reemplaza el IFC del repositorio.",
        key="ifc-upload",
    )

if uploaded_ifc is None:
    model_name = IFC_FILE.name
    with st.spinner("Preparando el modelo IFC para el visor…"):
        model_base64, model_codes = prepare_default_ifc_data()
else:
    ifc_content = uploaded_ifc.getvalue()
    model_name = uploaded_ifc.name
    with st.spinner("Preparando el modelo IFC para el visor…"):
        model_base64, model_codes = prepare_ifc_data(ifc_content)

budget_data = get_budget_data()

index_html = INDEX_FILE.read_text(encoding="utf-8")
if STREAMLIT_DATA_MARKER not in index_html:
    st.error("No se encontró el punto de integración de Streamlit en index.html.")
    st.stop()

embedded_data = {
    "modelName": model_name,
    "modelGzipBase64": model_base64,
    "modelCodes": model_codes,
    "budget": budget_data,
}
bootstrap = (
    '<script id="streamlit-data" type="application/json">'
    + safe_json_for_script(embedded_data)
    + "</script>"
)
index_html = index_html.replace(STREAMLIT_DATA_MARKER, bootstrap, 1)
index_html = index_html.replace("<body>", '<body class="streamlit-hosted">', 1)

st.iframe(index_html, height=920)

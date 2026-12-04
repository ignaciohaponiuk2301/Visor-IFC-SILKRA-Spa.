# Visor IFC · Partidas y materiales

Aplicación Streamlit para explorar un modelo IFC y relacionar sus elementos con
las partidas y materiales del itemizado Excel.

## Archivos que deben estar en la raíz del repositorio

- `streamlit_app.py` — entrada de Streamlit.
- `server.py` — lectura del IFC y del itemizado.
- `index.html` — interfaz y visor 3D.
- `requirements.txt` — dependencias de Python.
- `ISL_CCPDRZ_ARQ_MOD_005_T_.ifc` — modelo predeterminado.
- `ITEMIZADO G1.xlsx` — presupuesto y materiales predeterminados.

El IFC y el Excel pueden contener información sensible. La aplicación entrega
esos datos al navegador de quienes la usan. Despliega solo si tienes
autorización para compartirlos y configura el acceso de la app acorde a esa
autorización; que el repositorio sea privado no vuelve privados los datos que
la aplicación muestra.

El IFC supera los 25 MB y no se puede agregar desde el formulario web de carga
de archivos de GitHub. Inclúyelo con Git desde VS Code o GitHub Desktop (el
archivo está por debajo del límite de 100 MB por archivo de GitHub).

## Despliegue en Streamlit Community Cloud

1. Sube los archivos anteriores al repositorio de GitHub.
2. En Streamlit Community Cloud, crea una app y selecciona el repositorio, la
   rama y `streamlit_app.py` como archivo de entrada.
3. En las opciones avanzadas, selecciona Python 3.12.
4. Despliega la app.

La aplicación lee el IFC y el Excel en el servidor de Streamlit y los entrega
al visor sin depender de `127.0.0.1`. El IFC se comprime antes de enviarlo al
navegador. También puedes cargar otro IFC desde la app; el cambio solo aplica a
esa sesión y no reemplaza el archivo del repositorio.

## Ejecución local

Con Python 3.12:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Abre `http://localhost:8501`.

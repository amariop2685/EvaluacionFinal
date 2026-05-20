from pathlib import Path
from typing import Optional

import streamlit as st

from cv_optimizer.core import CVOptimizer, OptimizerInput


st.set_page_config(page_title="CV & LinkedIn Optimizer", page_icon="📄", layout="wide")
st.title("CV & LinkedIn Optimizer")
st.caption(
    "Herramienta local para modernizar CV y preparar contenido para LinkedIn sin automatizar acciones en la plataforma."
)

st.info(
    "Esta app NO hace login en LinkedIn, NO hace scraping y NO modifica cuentas. "
    "Solo genera texto para copiar y pegar manualmente."
)

with st.sidebar:
    st.header("Configuración")
    output_dir = st.text_input("Carpeta de salida", value="outputs")
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

col1, col2 = st.columns(2)

with col1:
    uploaded_pdf = st.file_uploader("CV actual en PDF", type=["pdf"])
    target_role = st.text_input(
        "Cargo objetivo",
        value="Líder de Operaciones y Transformación Digital",
    )
    positioning = st.text_area(
        "Posicionamiento profesional deseado",
        value=(
            "Líder de Operaciones y Transformación Digital con experiencia en ERP, "
            "supply chain, comercio exterior, inventario, automatización, administración, "
            "RRHH, e-commerce y tecnología aplicada al negocio, con proyección hacia "
            "gerencia general / CEO."
        ),
        height=140,
    )

with col2:
    new_experience = st.text_area(
        "Datos nuevos de experiencia laboral",
        placeholder="Pega aquí logros, fechas, empresas, responsabilidades e impacto.",
        height=200,
    )
    job_offer = st.text_area(
        "Oferta laboral (opcional)",
        placeholder="Pega la oferta para adaptar mejor el contenido.",
        height=180,
    )

if st.button("Generar contenidos", type="primary"):
    if not uploaded_pdf:
        st.error("Debes cargar tu CV en PDF.")
    elif not new_experience.strip():
        st.error("Debes agregar datos nuevos de experiencia laboral.")
    elif not target_role.strip():
        st.error("Debes indicar un cargo objetivo.")
    else:
        pdf_bytes = uploaded_pdf.read()
        optimizer = CVOptimizer()
        payload = OptimizerInput(
            cv_pdf_bytes=pdf_bytes,
            cv_filename=uploaded_pdf.name,
            new_experience=new_experience,
            target_role=target_role,
            desired_positioning=positioning,
            job_offer=job_offer or None,
        )

        with st.spinner("Procesando y generando archivos..."):
            results = optimizer.generate_all(payload, output_path)

        st.success("Contenido generado correctamente.")
        st.subheader("Vista previa")
        st.code(results["cv_executive_md"][:3000], language="markdown")

        st.subheader("Archivos guardados")
        for name, path in results["files"].items():
            st.write(f"- **{name}**: `{path}`")

        st.download_button(
            "Descargar CV ejecutivo (.md)",
            data=results["cv_executive_md"],
            file_name="cv_ejecutivo.md",
            mime="text/markdown",
        )

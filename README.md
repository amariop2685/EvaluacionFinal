# CV & LinkedIn Optimizer

Herramienta local para transformar un CV antiguo en PDF en contenido moderno y listo para copiar/pegar para:
- Operaciones
- ERP
- Supply Chain
- Transformación Digital
- Tecnología aplicada al negocio
- Gerencia / camino a CEO

## Cumplimiento de restricciones
- No hace login en LinkedIn.
- No hace web scraping de LinkedIn.
- No modifica cuentas automáticamente.
- Solo genera contenido para actualización manual.

## Entradas
- CV PDF actual.
- Datos nuevos de experiencia laboral.
- Cargo objetivo.
- Oferta laboral opcional.

## Salidas
Se guardan en `/outputs`:
- CV ejecutivo en Markdown.
- CV ATS-friendly en Markdown.
- Texto completo para LinkedIn (Headline, About, Experiencia, Skills, Featured).
- Carta de presentación.
- Mensaje corto para recruiters.
- Checklist de actualización manual de LinkedIn.
- Exportación adicional a DOCX del CV ejecutivo.

## Requisitos
```bash
pip install -r requirements.txt
```

## Ejecutar
```bash
streamlit run app.py
```

## Estructura
- `app.py`: interfaz local con Streamlit.
- `cv_optimizer/pdf_utils.py`: extracción de texto desde PDF.
- `cv_optimizer/core.py`: lógica de generación de contenido y exportación.
- `outputs/`: carpeta de resultados.

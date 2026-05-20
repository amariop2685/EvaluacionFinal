from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Optional

from docx import Document

from cv_optimizer.pdf_utils import extract_text_from_pdf_bytes


AREAS = [
    "Operaciones",
    "ERP",
    "Supply Chain",
    "Transformación Digital",
    "Tecnología aplicada al negocio",
    "Gerencia / camino a CEO",
]


@dataclass
class OptimizerInput:
    cv_pdf_bytes: bytes
    cv_filename: str
    new_experience: str
    target_role: str
    desired_positioning: str
    job_offer: Optional[str] = None


class CVOptimizer:
    def generate_all(self, payload: OptimizerInput, output_dir: Path) -> dict:
        original_text = extract_text_from_pdf_bytes(payload.cv_pdf_bytes)

        cv_executive = self._build_cv_executive(payload, original_text)
        cv_ats = self._build_cv_ats(payload, original_text)
        linkedin = self._build_linkedin(payload)
        cover_letter = self._build_cover_letter(payload)
        recruiter_msg = self._build_recruiter_message(payload)
        checklist = self._build_manual_checklist()

        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        files = {
            "cv_executive_docx": str(output_dir / f"cv_ejecutivo_{stamp}.docx"),
            "cv_executive_md": str(output_dir / f"cv_ejecutivo_{stamp}.md"),
            "cv_ats_md": str(output_dir / f"cv_ats_{stamp}.md"),
            "linkedin_text_md": str(output_dir / f"linkedin_{stamp}.md"),
            "cover_letter_md": str(output_dir / f"carta_{stamp}.md"),
            "recruiter_message_md": str(output_dir / f"mensaje_recruiter_{stamp}.md"),
            "linkedin_checklist_md": str(output_dir / f"checklist_linkedin_{stamp}.md"),
        }

        Path(files["cv_executive_md"]).write_text(cv_executive, encoding="utf-8")
        Path(files["cv_ats_md"]).write_text(cv_ats, encoding="utf-8")
        Path(files["linkedin_text_md"]).write_text(linkedin, encoding="utf-8")
        Path(files["cover_letter_md"]).write_text(cover_letter, encoding="utf-8")
        Path(files["recruiter_message_md"]).write_text(recruiter_msg, encoding="utf-8")
        Path(files["linkedin_checklist_md"]).write_text(checklist, encoding="utf-8")
        self._export_docx(cv_executive, Path(files["cv_executive_docx"]))

        return {
            "cv_executive_md": cv_executive,
            "cv_ats_md": cv_ats,
            "linkedin_text": linkedin,
            "cover_letter": cover_letter,
            "recruiter_message": recruiter_msg,
            "checklist": checklist,
            "files": files,
        }

    def _build_cv_executive(self, payload: OptimizerInput, old_cv: str) -> str:
        return f"""# CV Ejecutivo - {payload.target_role}

## Perfil
{payload.desired_positioning}

## Propuesta de valor
- Liderazgo integral de operaciones y optimización de procesos end-to-end.
- Experiencia implementando y estabilizando ecosistemas ERP con foco en resultados.
- Capacidad para conectar estrategia, analítica y ejecución operativa.
- Enfoque en productividad, servicio al cliente y escalabilidad del negocio.

## Experiencia destacada reciente
{payload.new_experience}

## Enfoque por áreas clave
{chr(10).join([f"- {a}" for a in AREAS])}

## Logros sugeridos para destacar
- Reducción de costos operativos y mejora de márgenes.
- Aumento del nivel de servicio y reducción de quiebres de stock.
- Automatización de procesos administrativos y comerciales.
- Mejora del ciclo order-to-cash y visibilidad de inventarios.

## Extracto base CV anterior
> {old_cv[:1800].replace(chr(10), ' ')}
"""

    def _build_cv_ats(self, payload: OptimizerInput, old_cv: str) -> str:
        offer_terms = payload.job_offer[:1500] if payload.job_offer else "(Sin oferta laboral adjunta)"
        return f"""# CV ATS-Friendly

## Título profesional
{payload.target_role}

## Resumen profesional
{payload.desired_positioning}

## Palabras clave ATS
Operaciones, ERP, Supply Chain, Transformación Digital, Automatización, Inventarios,
Comercio Exterior, RRHH, E-commerce, Tecnología aplicada al negocio, KPI, mejora continua.

## Experiencia profesional
{payload.new_experience}

## Adecuación a oferta laboral
{offer_terms}

## Recomendación ATS
Usar verbos de impacto + métricas + alcance regional o de negocio en cada logro.

## Referencia de CV original
{old_cv[:1200]}
"""

    def _build_linkedin(self, payload: OptimizerInput) -> str:
        return f"""# Contenido para LinkedIn (copiar y pegar manualmente)

## Headline
{payload.target_role} | ERP | Supply Chain | Transformación Digital | Tecnología aplicada al negocio | Proyección a Gerencia General / CEO

## About
{payload.desired_positioning}

Me especializo en alinear estrategia y ejecución para lograr eficiencia operativa, crecimiento sostenible y mayor capacidad de adaptación del negocio.

## Experiencia
{payload.new_experience}

## Skills sugeridas
- Operations Management
- ERP Implementation
- Supply Chain Management
- Inventory Optimization
- Process Automation
- Change Management
- Digital Transformation
- Business Technology
- KPI Management
- Cross-functional Leadership

## Featured (publicaciones/activos sugeridos)
- Caso de mejora operativa con KPIs antes/después.
- Proyecto ERP con resultados medibles.
- Iniciativa de transformación digital con impacto en productividad.
"""

    def _build_cover_letter(self, payload: OptimizerInput) -> str:
        return f"""# Carta de presentación

Estimado equipo de selección:

Me postulo al cargo de **{payload.target_role}**. Mi experiencia combina operaciones, implementación de ERP, supply chain y transformación digital, con foco en traducir la estrategia en resultados concretos de negocio.

{payload.desired_positioning}

En mis responsabilidades recientes he liderado mejoras operativas, profesionalización de procesos y adopción tecnológica para aumentar productividad, calidad de servicio y capacidad de escalamiento.

{payload.new_experience}

Quedo disponible para conversar sobre cómo puedo aportar valor desde el primer día.

Atentamente,

[Tu nombre]
"""

    def _build_recruiter_message(self, payload: OptimizerInput) -> str:
        return f"""Hola, [Nombre]. Soy un perfil orientado a {payload.target_role}, con experiencia en operaciones, ERP, supply chain y transformación digital. Estoy explorando oportunidades donde pueda acelerar resultados de negocio y evolución organizacional. ¿Podemos conversar 15 minutos esta semana?"""

    def _build_manual_checklist(self) -> str:
        return """# Checklist manual de actualización de LinkedIn

- [ ] Actualizar foto y banner profesional.
- [ ] Copiar y pegar el nuevo Headline.
- [ ] Reemplazar sección About por la versión optimizada.
- [ ] Actualizar experiencias con logros medibles.
- [ ] Añadir Skills sugeridas y priorizar las más estratégicas.
- [ ] Agregar contenido en Featured (casos, logros, documentos).
- [ ] Activar "Open to Work" manualmente (si aplica).
- [ ] Revisar URL pública y ortografía final del perfil.

> Recordatorio: esta herramienta no automatiza acciones dentro de LinkedIn.
"""


    def _export_docx(self, markdown_text: str, path: Path) -> None:
        doc = Document()
        for line in markdown_text.splitlines():
            if line.startswith("# "):
                doc.add_heading(line[2:].strip(), level=1)
            elif line.startswith("## "):
                doc.add_heading(line[3:].strip(), level=2)
            elif line.startswith("- "):
                doc.add_paragraph(line[2:].strip(), style="List Bullet")
            else:
                doc.add_paragraph(line)
        doc.save(path)

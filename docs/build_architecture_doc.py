from __future__ import annotations

from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DOCX = ROOT / "docs" / "product_academy_metrics_architecture_for_architect.docx"
LOGO_PATH = ROOT / "Latam-logo_.png"

NAVY = RGBColor(17, 40, 74)
MAGENTA = RGBColor(214, 33, 91)
TEXT = RGBColor(39, 51, 76)
MUTED = RGBColor(98, 111, 133)
LIGHT_FILL = "F4F7FB"
HEADER_FILL = "E9EEF6"
ACCENT_FILL = "F7E7EE"
WHITE = RGBColor(255, 255, 255)


def shade_cell(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_text(cell, text: str, *, bold: bool = False, color: RGBColor = TEXT, size: int = 10) -> None:
    cell.text = ""
    paragraph = cell.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = paragraph.add_run(text)
    run.bold = bold
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    run.font.color.rgb = color
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def set_column_widths(table, widths_in_inches: list[float]) -> None:
    for row in table.rows:
        for idx, width in enumerate(widths_in_inches):
            row.cells[idx].width = Inches(width)


def add_heading(doc: Document, text: str, level: int = 1) -> None:
    paragraph = doc.add_paragraph()
    paragraph.style = doc.styles["Heading 1" if level == 1 else "Heading 2" if level == 2 else "Heading 3"]
    paragraph.paragraph_format.space_before = Pt(12 if level == 1 else 8)
    paragraph.paragraph_format.space_after = Pt(6 if level == 1 else 4)
    run = paragraph.add_run(text)
    run.font.name = "Calibri"
    run.font.bold = True
    run.font.size = Pt(16 if level == 1 else 13 if level == 2 else 11)
    run.font.color.rgb = NAVY if level < 3 else MAGENTA


def add_paragraph(doc: Document, text: str, *, color: RGBColor = TEXT, bold_prefix: str | None = None) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(5)
    paragraph.paragraph_format.line_spacing = 1.1
    if bold_prefix and text.startswith(bold_prefix):
        first = paragraph.add_run(bold_prefix)
        first.bold = True
        first.font.name = "Calibri"
        first.font.size = Pt(11)
        first.font.color.rgb = color
        rest = paragraph.add_run(text[len(bold_prefix) :])
        rest.font.name = "Calibri"
        rest.font.size = Pt(11)
        rest.font.color.rgb = color
    else:
        run = paragraph.add_run(text)
        run.font.name = "Calibri"
        run.font.size = Pt(11)
        run.font.color.rgb = color


def add_bullets(doc: Document, items: list[str]) -> None:
    for item in items:
        paragraph = doc.add_paragraph(style="List Bullet")
        paragraph.paragraph_format.space_after = Pt(4)
        paragraph.paragraph_format.line_spacing = 1.1
        run = paragraph.add_run(item)
        run.font.name = "Calibri"
        run.font.size = Pt(11)
        run.font.color.rgb = TEXT


def add_numbered(doc: Document, items: list[str]) -> None:
    for item in items:
        paragraph = doc.add_paragraph(style="List Number")
        paragraph.paragraph_format.space_after = Pt(4)
        paragraph.paragraph_format.line_spacing = 1.1
        run = paragraph.add_run(item)
        run.font.name = "Calibri"
        run.font.size = Pt(11)
        run.font.color.rgb = TEXT


def add_key_value_table(doc: Document, rows: list[tuple[str, str]]) -> None:
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.style = "Table Grid"
    set_column_widths(table, [2.0, 4.5])
    headers = ["Campo", "Definicion"]
    for i, label in enumerate(headers):
        shade_cell(table.rows[0].cells[i], HEADER_FILL)
        set_cell_text(table.rows[0].cells[i], label, bold=True, color=NAVY)
    for key, value in rows:
        row = table.add_row().cells
        set_cell_text(row[0], key, bold=True)
        set_cell_text(row[1], value)


def add_connection_matrix(doc: Document) -> None:
    rows = [
        (
            "Google Classroom API",
            "Jobs de sincronizacion Python",
            "REST HTTPS / Classroom API",
            "OAuth 2.0 o service account con domain-wide delegation",
            "Programada o manual",
            "Cursos, coursework, roster, estado de inscripcion",
        ),
        (
            "Google Forms API",
            "Jobs de sincronizacion Python",
            "REST HTTPS / Forms API",
            "OAuth 2.0 con scopes de solo lectura",
            "Programada o manual",
            "Respuestas, timestamps, metadata del formulario",
        ),
        (
            "Google Drive API (opcional)",
            "Jobs de sincronizacion Python",
            "REST HTTPS / Drive API",
            "OAuth 2.0 con metadata readonly",
            "Bajo demanda",
            "Resolucion de IDs, metadatos y ubicacion de formularios",
        ),
        (
            "Cloud Scheduler",
            "Sync Jobs",
            "HTTP trigger o Pub/Sub segun decision de despliegue",
            "IAM de servicio",
            "Horario definido",
            "Orquestacion de sincronizaciones",
        ),
        (
            "Sync Jobs",
            "BigQuery raw",
            "BigQuery API / SDK Python",
            "IAM de escritura",
            "Por corrida",
            "Carga incremental de datasets crudos",
        ),
        (
            "BigQuery raw",
            "BigQuery curated / views",
            "SQL transformacional",
            "IAM de lectura/escritura",
            "Por corrida",
            "Normalizacion, deduplicacion y metricas base",
        ),
        (
            "FastAPI",
            "BigQuery curated",
            "SDK Python / consultas SQL parametrizadas",
            "IAM de lectura",
            "On demand",
            "Lectura de metricas y detalle por vista",
        ),
        (
            "Next.js UI",
            "FastAPI",
            "HTTP JSON",
            "Interna o protegida por autenticacion futura",
            "Interactiva",
            "Consumo de overview, modulos, areas, alumnos y feedback",
        ),
        (
            "Secret Manager",
            "Sync Jobs y FastAPI",
            "Secret Manager API",
            "IAM por servicio",
            "En arranque o runtime",
            "Credenciales, IDs de recursos y configuracion sensible",
        ),
        (
            "Cloud Logging / Monitoring",
            "Todos los servicios",
            "Agentes nativos GCP",
            "IAM de observabilidad",
            "Continuo",
            "Logs, errores, latencia y salud operacional",
        ),
    ]

    table = doc.add_table(rows=1, cols=6)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.style = "Table Grid"
    set_column_widths(table, [1.1, 1.15, 1.1, 1.2, 0.8, 1.15])
    headers = ["Origen", "Destino", "Mecanismo", "Autenticacion", "Frecuencia", "Datos"]
    for i, header in enumerate(headers):
        shade_cell(table.rows[0].cells[i], HEADER_FILL)
        set_cell_text(table.rows[0].cells[i], header, bold=True, color=NAVY, size=9)
    for item in rows:
        cells = table.add_row().cells
        for idx, value in enumerate(item):
            set_cell_text(cells[idx], value, size=9)


def add_api_sources_table(doc: Document) -> None:
    rows = [
        ("Google Classroom API", "Cursos, trabajo en clase, roster y submissions", "https://developers.google.com/workspace/classroom/guides/get-started"),
        ("Classroom auth and scopes", "Definicion de scopes y permisos", "https://developers.google.com/workspace/classroom/guides/auth"),
        ("Classroom domain-wide delegation", "Acceso institucional administrado", "https://developers.google.com/workspace/classroom/guides/key-concepts/domain-wide-delegation"),
        ("Google Forms API", "Lectura de respuestas y metadata", "https://developers.google.com/workspace/forms/api/guides/retrieve-forms-responses"),
        ("Forms responses list method", "Endpoint formal de respuestas", "https://developers.google.com/workspace/forms/api/reference/rest/v1/forms.responses/list"),
        ("Google Drive API", "Metadatos y apoyo para resolver formularios", "https://developers.google.com/workspace/drive/api/guides/about-sdk"),
        ("Drive API auth", "Scopes de lectura de metadata y archivos", "https://developers.google.com/workspace/drive/api/guides/api-specific-auth"),
        ("BigQuery", "Almacen analitico objetivo", "https://docs.cloud.google.com/bigquery/docs/introduction"),
        ("Cloud Run", "Hosting objetivo de API y frontend", "https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run"),
        ("Cloud Scheduler", "Disparador futuro de jobs", "https://docs.cloud.google.com/scheduler/docs/overview"),
        ("Secret Manager", "Gestion futura de secretos", "https://docs.cloud.google.com/secret-manager/docs/overview"),
    ]
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.style = "Table Grid"
    set_column_widths(table, [1.7, 2.2, 2.6])
    headers = ["Fuente oficial", "Uso en la plataforma", "URL"]
    for i, header in enumerate(headers):
        shade_cell(table.rows[0].cells[i], ACCENT_FILL)
        set_cell_text(table.rows[0].cells[i], header, bold=True, color=NAVY)
    for source, purpose, url in rows:
        cells = table.add_row().cells
        set_cell_text(cells[0], source, bold=True, size=9)
        set_cell_text(cells[1], purpose, size=9)
        set_cell_text(cells[2], url, size=8, color=MUTED)


def add_architecture_flow_table(doc: Document) -> None:
    table = doc.add_table(rows=2, cols=5)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    set_column_widths(table, [1.15, 1.25, 1.2, 1.15, 1.3])
    top = table.rows[0].cells
    labels = [
        "Fuentes Google Workspace",
        "Jobs de extraccion y normalizacion",
        "Capa analitica",
        "Capa de servicios",
        "Consumo y operacion",
    ]
    fills = [HEADER_FILL, ACCENT_FILL, HEADER_FILL, ACCENT_FILL, HEADER_FILL]
    for idx, label in enumerate(labels):
        shade_cell(top[idx], fills[idx])
        set_cell_text(top[idx], label, bold=True, color=NAVY)
    bottom = table.rows[1].cells
    values = [
        "Classroom API\nForms API\nDrive API opcional",
        "sync_classroom.py\nsync_forms.py\nnormalize_data.py\ncontent_map",
        "BigQuery raw\nBigQuery curated\nviews de metricas",
        "FastAPI\nrepositorios\nschemas\nservicios",
        "Next.js dashboard\nusuarios internos\nCloud Scheduler\nSecret Manager\nObservabilidad",
    ]
    for idx, value in enumerate(values):
        set_cell_text(bottom[idx], value)


def configure_styles(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Inches(0.9)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.9)
    section.right_margin = Inches(0.9)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)

    for style_name in ["Heading 1", "Heading 2", "Heading 3"]:
        style = doc.styles[style_name]
        style.font.name = "Calibri"
        style.font.color.rgb = NAVY


def add_cover(doc: Document) -> None:
    if LOGO_PATH.exists():
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.add_run().add_picture(str(LOGO_PATH), width=Inches(2.7))

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_before = Pt(12)
    title.paragraph_format.space_after = Pt(8)
    run = title.add_run("Arquitectura de Product Academy Metrics")
    run.font.name = "Calibri"
    run.font.size = Pt(22)
    run.bold = True
    run.font.color.rgb = NAVY

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(4)
    run = subtitle.add_run("Diseno objetivo de plataforma, integraciones, seguridad y despliegue futuro")
    run.font.name = "Calibri"
    run.font.size = Pt(12)
    run.font.color.rgb = MUTED

    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    meta.paragraph_format.space_after = Pt(18)
    run = meta.add_run(f"Version 1.0 | Fecha: {date.today().isoformat()} | Documento para revision de arquitectura")
    run.font.name = "Calibri"
    run.font.size = Pt(10)
    run.font.color.rgb = MAGENTA

    callout = doc.add_table(rows=1, cols=1)
    callout.alignment = WD_TABLE_ALIGNMENT.CENTER
    callout.style = "Table Grid"
    shade_cell(callout.rows[0].cells[0], LIGHT_FILL)
    set_cell_text(
        callout.rows[0].cells[0],
        "Este documento describe la arquitectura objetivo de la plataforma analitica de PM Academy. "
        "No implica despliegue ejecutado ni uso de credenciales reales. La implementacion actual sigue siendo local-first con mocks.",
        color=TEXT,
        size=11,
    )
    doc.add_paragraph()


def build_document() -> Path:
    doc = Document()
    configure_styles(doc)
    add_cover(doc)

    add_heading(doc, "1. Resumen ejecutivo", 1)
    add_paragraph(
        doc,
        "Product Academy Metrics es una plataforma analitica orientada a visualizar adopcion, avance, aprendizaje, utilidad percibida y feedback de PM Academy. "
        "La operacion actual parte en modo local-first con FastAPI, Next.js y datos sinteticos, pero la arquitectura objetivo fue pensada para integrarse con Google Classroom, Google Forms y, cuando haga falta, Google Drive, para consolidar la informacion en BigQuery y servirla a un dashboard web propio."
    )
    add_bullets(
        doc,
        [
            "Fuente operativa primaria esperada: Google Classroom y Google Forms.",
            "Capa de ingestion: jobs Python desacoplados de la API y del frontend.",
            "Capa analitica objetivo: BigQuery con tablas raw, tablas curadas y vistas de metricas.",
            "Capa de servicio: FastAPI con repositorios reemplazables para evolucionar desde mocks hacia BigQuery.",
            "Capa de presentacion: Next.js para vistas ejecutivas de overview, modulos, areas, alumnos y feedback.",
        ],
    )

    add_heading(doc, "2. Alcance funcional", 1)
    add_paragraph(doc, "La plataforma debe soportar las siguientes capacidades de negocio en su estado objetivo:")
    add_bullets(
        doc,
        [
            "Monitorear alumnos inscritos, avance por contenido y avance por modulo.",
            "Calcular desempeno academico: nota promedio, maxima, minima y utilidad percibida.",
            "Desagregar indicadores por area o jornada.",
            "Exponer detalle de alumnos que respondieron y alumnos pendientes.",
            "Consolidar feedback cualitativo por modulo, contenido y area.",
            "Permitir evolucion del modelo sin reescribir la capa visual ni la API.",
        ],
    )

    add_heading(doc, "3. Principios de arquitectura", 1)
    add_bullets(
        doc,
        [
            "Local-first para desarrollo y validacion funcional temprana.",
            "Desacoplamiento entre ingestion, modelado analitico, API y frontend.",
            "Reemplazo progresivo de mocks por conectores reales sin romper contratos funcionales.",
            "Separacion entre datos crudos, datos normalizados y metricas publicadas.",
            "Uso de permisos minimos, secretos externos al repositorio y ejecucion sin credenciales embebidas.",
        ],
    )

    add_heading(doc, "4. Vista objetivo de arquitectura", 1)
    add_paragraph(doc, "La siguiente vista resume la cadena de valor completa de la plataforma:")
    add_architecture_flow_table(doc)
    add_paragraph(
        doc,
        "Flujo principal: Google Classroom y Google Forms actuan como sistemas fuente; los jobs Python extraen datos y los normalizan; BigQuery consolida y expone la capa analitica; FastAPI consulta el modelo curado; Next.js consume los endpoints para mostrar metricas ejecutivas. Cloud Scheduler, Secret Manager y observabilidad operan como servicios transversales."
    )

    add_heading(doc, "5. Componentes y responsabilidades", 1)
    add_key_value_table(
        doc,
        [
            ("Google Classroom API", "Fuente de cursos, alumnos inscritos, publicaciones de trabajo en clase y metadatos de contenidos."),
            ("Google Forms API", "Fuente de respuestas, timestamps, puntajes y feedback asociado a cada contenido."),
            ("Google Drive API", "Componente opcional para resolver metadata o relaciones entre archivos y formularios cuando Forms no sea suficiente."),
            ("Jobs Python", "Extraccion, validacion, enriquecimiento, normalizacion y carga de datos hacia la capa analitica."),
            ("BigQuery raw", "Zona de aterrizaje con datos crudos para trazabilidad y reprocesos."),
            ("BigQuery curated", "Tablas limpias y vistas orientadas a negocio para metricas y consultas API."),
            ("FastAPI", "Exposicion de endpoints internos de metricas, alumnos, feedback y estado de sincronizacion."),
            ("Next.js", "Dashboard ejecutivo y operativo para usuarios internos."),
            ("Cloud Scheduler", "Disparador de sincronizaciones periodicas futuras."),
            ("Secret Manager", "Almacenamiento de credenciales, IDs y configuracion sensible fuera del codigo."),
        ],
    )

    add_heading(doc, "6. Flujos de integracion", 1)
    add_numbered(
        doc,
        [
            "Sincronizacion de estructura academica: leer cursos, alumnos inscritos y contenidos publicados en Classroom.",
            "Resolucion de formularios: mapear cada contenido con su Google Form correspondiente y completar metadata faltante con Drive si fuese necesario.",
            "Sincronizacion de respuestas: leer respuestas de Forms, puntajes, rating de utilidad y feedback libre.",
            "Normalizacion: homogeneizar areas, IDs, timestamps, escalas de puntaje y llaves de cruce entre estudiantes, contenidos y respuestas.",
            "Carga analitica: persistir raw, curar entidades y calcular vistas derivadas como completion_status, promedios, minimos y maximos.",
            "Publicacion de metricas: FastAPI consulta la capa curada y entrega respuestas JSON listas para la UI.",
        ],
    )

    add_heading(doc, "7. Matriz de conexiones", 1)
    add_connection_matrix(doc)

    add_heading(doc, "8. Modelo de datos objetivo", 1)
    add_paragraph(doc, "El modelo de datos esperado para BigQuery debe mantener estas entidades base:")
    add_bullets(
        doc,
        [
            "students: identidad del alumno, curso, estado de inscripcion y timestamps de control.",
            "contents: modulo, nombre del contenido, coursework de Classroom, form asociado y estado de liberacion.",
            "form_responses: respuesta del alumno con score, max_score, normalized_score, utility_rating, feedback_text y submitted_at.",
            "question_responses: detalle por pregunta para analisis mas fino de aprendizaje y aciertos.",
            "completion_status: vista derivada que indica estado por alumno y contenido, fecha de envio y dias para completar.",
        ],
    )
    add_paragraph(
        doc,
        "La capa curada debe incorporar reglas de estandarizacion de areas o jornadas, control de duplicados, trazabilidad de respuestas tardias y soporte para futuras liberaciones de modulos 4, 5 y 6 sin alterar el contrato de consumo."
    )

    add_heading(doc, "9. Seguridad y control de acceso", 1)
    add_bullets(
        doc,
        [
            "No almacenar credentials.json, tokens OAuth ni service account keys dentro del repositorio.",
            "Usar Secret Manager para secretos productivos cuando la plataforma pase a GCP.",
            "Aplicar IAM por servicio: jobs con permisos de lectura de APIs fuente y escritura en BigQuery; API con permisos de lectura de BigQuery y lectura de secretos necesarios.",
            "Validar con el administrador Google Workspace si el acceso ideal a Classroom y Forms se resolvera con OAuth delegado o con domain-wide delegation.",
            "Mantener scopes de solo lectura siempre que el caso de uso lo permita.",
        ],
    )
    add_paragraph(
        doc,
        "Scopes de referencia esperados: Classroom para roster, emails y submissions; Forms para respuestas; Drive para metadata y lectura puntual. La combinacion exacta debe cerrarse junto con seguridad e infraestructura cuando exista ambiente habilitado."
    )

    add_heading(doc, "10. Despliegue futuro y topologia operativa", 1)
    add_bullets(
        doc,
        [
            "Frontend Next.js desplegado en Cloud Run.",
            "Backend FastAPI desplegado en Cloud Run.",
            "Jobs de sincronizacion ejecutados como procesos Python desacoplados; pueden evolucionar a Cloud Run Jobs o servicio HTTP interno, segun decision de arquitectura.",
            "BigQuery como base analitica central.",
            "Cloud Scheduler como disparador de corridas.",
            "Cloud Logging y Cloud Monitoring como capa base de observabilidad.",
        ],
    )
    add_paragraph(
        doc,
        "La implementacion actual ya prepara esa evolucion: repositorios desacoplados en backend, datos mock reemplazables y documentacion local-first. El despliegue a GCP no forma parte de este documento ni ha sido ejecutado."
    )

    add_heading(doc, "11. Riesgos, decisiones pendientes y prerequisitos", 1)
    add_bullets(
        doc,
        [
            "Definir estrategia final de autenticacion con Google Workspace y aprobacion de scopes.",
            "Confirmar si Google Forms entrega todos los metadatos requeridos o si Drive sera obligatorio en algunos casos.",
            "Cerrar criterio de identificacion univoca entre alumno, contenido y formulario para evitar ambiguedades.",
            "Definir frecuencia de sincronizacion aceptable y politica de reprocesos.",
            "Alinear observabilidad, retencion de logs y control de costos en BigQuery antes de produccion.",
        ],
    )

    add_heading(doc, "12. APIs oficiales y fuentes de referencia", 1)
    add_api_sources_table(doc)

    add_heading(doc, "13. Recomendacion de cierre para arquitectura", 1)
    add_paragraph(
        doc,
        "La recomendacion es validar esta plataforma como una arquitectura en cuatro capas: fuentes Google Workspace, ingestion Python, BigQuery como capa analitica y experiencia web desacoplada. "
        "Ese enfoque reduce riesgo, conserva trazabilidad y permite pasar del MVP local a una version productiva sin redisenar el producto. "
        "El siguiente hito natural es que arquitectura e infraestructura definan la modalidad de autenticacion, el patron de ejecucion de jobs y la estrategia de despliegue en Cloud Run."
    )

    doc.save(OUTPUT_DOCX)
    return OUTPUT_DOCX


if __name__ == "__main__":
    path = build_document()
    print(path)

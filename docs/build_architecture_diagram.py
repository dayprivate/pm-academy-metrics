from __future__ import annotations

from pathlib import Path
from textwrap import wrap

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT_PNG = ROOT / "docs" / "product_academy_metrics_architecture_diagram.png"
OUT_PDF = ROOT / "docs" / "product_academy_metrics_architecture_diagram.pdf"

WIDTH = 2200
HEIGHT = 1400
BG = "#F4F7FB"
NAVY = "#12284A"
MAGENTA = "#D61F5B"
PURPLE = "#4B1FA7"
TEXT = "#26334C"
MUTED = "#5E7088"
WHITE = "#FFFFFF"
LINE = "#A8B4C8"
LIGHT_BLUE = "#EAF0F7"
LIGHT_PINK = "#F8E8EE"
LIGHT_PURPLE = "#EEE8FB"
LIGHT_GREEN = "#E7F5ED"
GREEN = "#1F8A5B"
ORANGE = "#C97810"


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = []
    if bold:
        candidates.extend(
            [
                "C:/Windows/Fonts/calibrib.ttf",
                "C:/Windows/Fonts/arialbd.ttf",
                "C:/Windows/Fonts/segoeuib.ttf",
            ]
        )
    else:
        candidates.extend(
            [
                "C:/Windows/Fonts/calibri.ttf",
                "C:/Windows/Fonts/arial.ttf",
                "C:/Windows/Fonts/segoeui.ttf",
            ]
        )
    for candidate in candidates:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default()


TITLE_FONT = load_font(54, bold=True)
SUBTITLE_FONT = load_font(24)
SECTION_FONT = load_font(28, bold=True)
BOX_TITLE_FONT = load_font(24, bold=True)
BOX_BODY_FONT = load_font(18)
SMALL_FONT = load_font(16)


def draw_wrapped_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    box: tuple[int, int, int, int],
    font: ImageFont.ImageFont,
    fill: str,
    line_gap: int = 8,
) -> None:
    x1, y1, x2, y2 = box
    max_width = x2 - x1
    avg_char_width = max(7, int(draw.textlength("ABCDEFGHIJKLMNOPQRSTUVWXYZ", font=font) / 26))
    max_chars = max(12, max_width // avg_char_width)
    lines: list[str] = []
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            lines.append("")
            continue
        lines.extend(wrap(paragraph, width=max_chars))
    y = y1
    for line in lines:
        draw.text((x1, y), line, font=font, fill=fill)
        bbox = draw.textbbox((x1, y), line or " ", font=font)
        y += (bbox[3] - bbox[1]) + line_gap
        if y > y2:
            break


def rounded_box(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int, int, int],
    title: str,
    body: str,
    fill: str,
    outline: str,
    title_fill: str = NAVY,
) -> None:
    draw.rounded_rectangle(xy, radius=28, fill=fill, outline=outline, width=3)
    x1, y1, x2, y2 = xy
    draw.text((x1 + 24, y1 + 18), title, font=BOX_TITLE_FONT, fill=title_fill)
    draw_wrapped_text(
        draw,
        body,
        (x1 + 24, y1 + 60, x2 - 24, y2 - 20),
        BOX_BODY_FONT,
        TEXT,
        line_gap=6,
    )


def arrow(
    draw: ImageDraw.ImageDraw,
    start: tuple[int, int],
    end: tuple[int, int],
    color: str,
    width: int = 6,
    label: str | None = None,
    label_offset: tuple[int, int] = (0, 0),
) -> None:
    draw.line([start, end], fill=color, width=width)
    ex, ey = end
    sx, sy = start
    if abs(ex - sx) >= abs(ey - sy):
        direction = 1 if ex >= sx else -1
        points = [(ex, ey), (ex - 18 * direction, ey - 10), (ex - 18 * direction, ey + 10)]
    else:
        direction = 1 if ey >= sy else -1
        points = [(ex, ey), (ex - 10, ey - 18 * direction), (ex + 10, ey - 18 * direction)]
    draw.polygon(points, fill=color)
    if label:
        mx = (sx + ex) // 2 + label_offset[0]
        my = (sy + ey) // 2 + label_offset[1]
        bbox = draw.textbbox((mx, my), label, font=SMALL_FONT)
        pad = 10
        draw.rounded_rectangle(
            (bbox[0] - pad, bbox[1] - pad, bbox[2] + pad, bbox[3] + pad),
            radius=12,
            fill=WHITE,
            outline=color,
            width=2,
        )
        draw.text((mx, my), label, font=SMALL_FONT, fill=color)


def dashed_link(
    draw: ImageDraw.ImageDraw,
    start: tuple[int, int],
    end: tuple[int, int],
    color: str,
    dash: int = 12,
    gap: int = 10,
    width: int = 4,
    label: str | None = None,
) -> None:
    x1, y1 = start
    x2, y2 = end
    total = max(abs(x2 - x1), abs(y2 - y1))
    if total == 0:
        return
    steps = max(1, total // (dash + gap))
    for i in range(steps):
        t1 = i / steps
        t2 = min(1, (i + 0.6) / steps)
        ax = int(x1 + (x2 - x1) * t1)
        ay = int(y1 + (y2 - y1) * t1)
        bx = int(x1 + (x2 - x1) * t2)
        by = int(y1 + (y2 - y1) * t2)
        draw.line((ax, ay, bx, by), fill=color, width=width)
    if label:
        mx = (x1 + x2) // 2
        my = (y1 + y2) // 2
        bbox = draw.textbbox((mx, my), label, font=SMALL_FONT)
        draw.rounded_rectangle(
            (bbox[0] - 10, bbox[1] - 8, bbox[2] + 10, bbox[3] + 8),
            radius=10,
            fill=WHITE,
            outline=color,
            width=2,
        )
        draw.text((mx, my), label, font=SMALL_FONT, fill=color)


def main() -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)

    draw.rounded_rectangle((40, 32, WIDTH - 40, HEIGHT - 32), radius=36, fill=BG, outline="#D8E0EB", width=2)

    draw.text((90, 70), "Product Academy Metrics", font=TITLE_FONT, fill=NAVY)
    draw.text((90, 138), "Arquitectura objetivo de plataforma y conexiones end-to-end", font=SUBTITLE_FONT, fill=MUTED)

    draw.text((90, 215), "Fuentes y orquestacion", font=SECTION_FONT, fill=NAVY)
    draw.text((780, 215), "Datos y servicios", font=SECTION_FONT, fill=NAVY)
    draw.text((1590, 215), "Consumo y operacion", font=SECTION_FONT, fill=NAVY)

    classroom = (90, 270, 470, 450)
    forms = (90, 490, 470, 670)
    drive = (90, 710, 470, 860)
    scheduler = (90, 920, 470, 1055)

    jobs = (610, 320, 990, 545)
    normalization = (610, 610, 990, 835)
    secrets = (610, 900, 990, 1055)

    bq_raw = (1140, 275, 1520, 470)
    bq_curated = (1140, 545, 1520, 770)
    api = (1140, 845, 1520, 1055)

    web = (1670, 300, 2050, 500)
    logging = (1670, 605, 2050, 770)
    cloud_run = (1670, 845, 2050, 1055)

    rounded_box(
        draw,
        classroom,
        "Google Classroom API",
        "Cursos, alumnos inscritos, roster, coursework, estado de liberacion de contenidos y relacion con modulos.",
        LIGHT_BLUE,
        NAVY,
    )
    rounded_box(
        draw,
        forms,
        "Google Forms API",
        "Respuestas, timestamp de envio, score, max_score, rating de utilidad y feedback cualitativo por contenido.",
        LIGHT_PINK,
        MAGENTA,
        title_fill=MAGENTA,
    )
    rounded_box(
        draw,
        drive,
        "Google Drive API (opcional)",
        "Apoyo para resolver metadatos, ubicacion de formularios, nombres de archivos e IDs cuando Forms no alcance.",
        LIGHT_PURPLE,
        PURPLE,
        title_fill=PURPLE,
    )
    rounded_box(
        draw,
        scheduler,
        "Cloud Scheduler",
        "Disparo futuro de sincronizaciones programadas. En local puede reemplazarse por corrida manual.",
        LIGHT_GREEN,
        GREEN,
        title_fill=GREEN,
    )

    rounded_box(
        draw,
        jobs,
        "Jobs Python de sincronizacion",
        "sync_classroom.py | sync_forms.py | sync_all.py\nLectura de APIs, validacion inicial, manejo incremental y trazabilidad de ejecuciones.",
        WHITE,
        NAVY,
    )
    rounded_box(
        draw,
        normalization,
        "Normalizacion y mapeo",
        "content_map, homologacion de areas, deduplicacion, cruce alumno-contenido-formulario y calculo de campos derivados.",
        WHITE,
        MAGENTA,
        title_fill=MAGENTA,
    )
    rounded_box(
        draw,
        secrets,
        "Secret Manager",
        "Almacenamiento futuro de secretos, IDs, tokens y configuracion sensible. Nunca dentro del repositorio.",
        LIGHT_GREEN,
        GREEN,
        title_fill=GREEN,
    )

    rounded_box(
        draw,
        bq_raw,
        "BigQuery raw",
        "Aterrizaje de datos crudos para reproceso, auditoria y trazabilidad de origen.",
        WHITE,
        NAVY,
    )
    rounded_box(
        draw,
        bq_curated,
        "BigQuery curated + views",
        "students, contents, form_responses, question_responses y completion_status. Base para metricas y analitica.",
        WHITE,
        PURPLE,
        title_fill=PURPLE,
    )
    rounded_box(
        draw,
        api,
        "FastAPI",
        "Capa de servicios para overview, modulos, contenidos, areas, alumnos, feedback y estado de sync.",
        WHITE,
        MAGENTA,
        title_fill=MAGENTA,
    )

    rounded_box(
        draw,
        web,
        "Next.js Dashboard",
        "Overview, Modulos, Areas, Alumnos y Feedback. Experiencia ejecutiva local-first y luego desplegable en Cloud Run.",
        LIGHT_BLUE,
        NAVY,
    )
    rounded_box(
        draw,
        logging,
        "Cloud Logging / Monitoring",
        "Logs, errores, latencia, salud de procesos, alertas operativas y seguimiento de corridas.",
        LIGHT_GREEN,
        GREEN,
        title_fill=GREEN,
    )
    rounded_box(
        draw,
        cloud_run,
        "Cloud Run",
        "Hosting futuro de frontend y backend. Escalado administrado y despliegue posterior manual.",
        LIGHT_PINK,
        MAGENTA,
        title_fill=MAGENTA,
    )

    arrow(draw, (470, 360), (610, 400), NAVY, label="REST + OAuth 2.0")
    arrow(draw, (470, 580), (610, 440), MAGENTA, label="Forms responses")
    arrow(draw, (470, 785), (610, 480), PURPLE, label="Metadata opcional")
    arrow(draw, (470, 990), (610, 990), GREEN, label="Trigger programado")

    arrow(draw, (990, 430), (1140, 370), NAVY, label="Carga raw")
    arrow(draw, (800, 545), (800, 610), MAGENTA, label="Transformacion")
    arrow(draw, (990, 720), (1140, 655), PURPLE, label="Tablas curadas")
    arrow(draw, (1330, 770), (1330, 845), MAGENTA, label="Consultas SQL")

    arrow(draw, (1520, 950), (1670, 400), NAVY, label="JSON / HTTP")
    dashed_link(draw, (800, 900), (800, 835), GREEN, label="Secrets a jobs")
    dashed_link(draw, (990, 980), (1140, 980), GREEN, label="Secrets a API")

    dashed_link(draw, (1860, 845), (1860, 770), GREEN, label="Deploy / runtime")
    dashed_link(draw, (1860, 770), (1860, 500), GREEN, label="Hosting frontend")
    dashed_link(draw, (1860, 845), (1520, 950), GREEN, label="Hosting backend")

    dashed_link(draw, (1860, 605), (1860, 500), ORANGE, label="UX y errores")
    dashed_link(draw, (1860, 605), (1520, 950), ORANGE, label="API logs")
    dashed_link(draw, (1860, 605), (800, 430), ORANGE, label="Job logs")

    legend = (90, 1130, 2050, 1300)
    draw.rounded_rectangle(legend, radius=24, fill=WHITE, outline="#D9E2EE", width=2)
    draw.text((120, 1160), "Lectura de la arquitectura", font=BOX_TITLE_FONT, fill=NAVY)
    legend_text = (
        "1. Classroom, Forms y Drive son las fuentes operativas esperadas.\n"
        "2. Los jobs Python sincronizan y normalizan antes de publicar a BigQuery.\n"
        "3. BigQuery separa raw de curated para trazabilidad y consumo estable.\n"
        "4. FastAPI desacopla la UI del almacen analitico.\n"
        "5. Cloud Scheduler, Secret Manager, Cloud Run y Observabilidad son servicios transversales del estado futuro en GCP."
    )
    draw_wrapped_text(draw, legend_text, (120, 1200, 1500, 1285), BOX_BODY_FONT, TEXT, line_gap=7)

    draw.text((1580, 1160), "Fuentes oficiales a usar", font=BOX_TITLE_FONT, fill=NAVY)
    sources = (
        "developers.google.com/workspace/classroom\n"
        "developers.google.com/workspace/forms\n"
        "developers.google.com/workspace/drive\n"
        "docs.cloud.google.com/bigquery\n"
        "docs.cloud.google.com/run\n"
        "docs.cloud.google.com/scheduler\n"
        "docs.cloud.google.com/secret-manager"
    )
    draw_wrapped_text(draw, sources, (1580, 1200, 2010, 1285), SMALL_FONT, MUTED, line_gap=5)

    image.save(OUT_PNG, format="PNG")
    image.save(OUT_PDF, format="PDF", resolution=150.0)
    print(OUT_PNG)
    print(OUT_PDF)


if __name__ == "__main__":
    main()

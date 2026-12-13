
# IMPORTACIONES #

import json
from pathlib import Path
from html import escape


# CONFIGURACIÓN #

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "github_stats.json"
OUTPUT = ROOT / "assets" / "stats.svg"

WIDTH = 900
HEIGHT = 710

BG = "#0D1117"
PANEL = "#161B22"
BORDER = "#334155"
GREEN = "#34D399"
WHITE = "#F1F5F9"
MUTED = "#94A3B8"

FONT = "Consolas, monospace"

MONTHS = [
    "Ene", "Feb", "Mar", "Abr",
    "May", "Jun", "Jul", "Ago",
    "Sep", "Oct", "Nov", "Dic"
]

# FUNCIONES GRÁFICAS #

def text(x, y, content, color=WHITE,
         size=13, anchor="start", weight="normal"):

    return f"""
    <text x="{x}" y="{y}"
          fill="{color}"
          font-family="{FONT}"
          font-size="{size}"
          font-weight="{weight}"
          text-anchor="{anchor}">
        {escape(str(content))}
    </text>
    """


def rect(x, y, w, h, fill=PANEL,
         stroke="none", radius=8):

    return f"""
    <rect x="{x}" y="{y}"
          width="{w}" height="{h}"
          rx="{radius}"
          fill="{fill}"
          stroke="{stroke}"/>
    """


def line(x1, y1, x2, y2,
         color=BORDER, opacity=1):

    return f"""
    <line x1="{x1}" y1="{y1}"
          x2="{x2}" y2="{y2}"
          stroke="{color}"
          opacity="{opacity}"/>
    """

# ANIMACIONES #

def fade_in(content, delay=0):

    return f"""
    <g opacity="1">
        <animate attributeName="opacity"
                 from="0" to="1"
                 begin="{delay}s"
                 dur="0.8s"
                 fill="freeze"/>
        {content}
    </g>
    """


def animated_border(x, y, w, h, color):

    return f"""
    <rect x="{x}" y="{y}"
          width="{w}" height="{h}"
          rx="8"
          fill="none"
          stroke="{color}"
          stroke-width="1"
          stroke-opacity="0.6">

        <animate attributeName="stroke-opacity"
                 values="0.3;1;0.3"
                 dur="4s"
                 repeatCount="indefinite"/>

    </rect>
    """


def status_led(x, y, color=GREEN):

    return f"""
    <circle cx="{x}" cy="{y}"
            r="4" fill="{color}">

        <animate attributeName="opacity"
                 values="1;0.3;1"
                 dur="2s"
                 repeatCount="indefinite"/>

    </circle>
    """


def terminal_command(x, y, command, name):

    width = len(command) * 9

    return f"""
    <defs>
        <clipPath id="{name}">
            <rect x="{x}" y="{y - 18}"
                  width="{width}" height="24">

                <animate attributeName="width"
                         from="0" to="{width}"
                         dur="2s"
                         fill="freeze"/>

            </rect>
        </clipPath>
    </defs>

    <g clip-path="url(#{name})">
        {text(x, y, command, GREEN, 14)}
    </g>

    <rect x="{x + width}" y="{y - 13}"
          width="7" height="15"
          fill="{GREEN}">

        <animate attributeName="opacity"
                 values="1;0;1"
                 dur="1s"
                 repeatCount="indefinite"/>

    </rect>
    """

# ENCABEZADO #

def header():

    content = rect(
        2, 2, 896, 40,
        PANEL, radius=10
    )

    colors = [
        "#F87171",
        "#FBBF24",
        "#34D399"
    ]

    for i, color in enumerate(colors):

        content += f"""
        <circle cx="{23 + i * 21}"
                cy="22"
                r="5"
                fill="{color}"/>
        """

    content += text(
        450, 26,
        "elian@github: ~/analytics",
        MUTED, 13, "middle"
    )

    content += text(
        875, 26,
        "ANALYTICS / ER",
        MUTED, 10, "end"
    )

    content += terminal_command(
        25, 72,
        "$ github --stats --all",
        "command-stats"
    )

    content += status_led(30, 95)

    content += text(
        43, 99,
        "GITHUB API / SINCRONIZACIÓN AUTOMÁTICA",
        MUTED, 11
    )

    return content

# TARJETAS DE ESTADÍSTICAS #

def stat_card(x, y, label, value,
              color, delay=0):

    w = 276
    h = 90

    content = rect(x, y, w, h)

    content += animated_border(
        x, y, w, h, color
    )

    content += text(
        x + 15, y + 24,
        label, color, 12
    )

    content += text(
        x + 15, y + 65,
        f"{value:,}".replace(",", "."),
        WHITE, 34,
        weight="bold"
    )

    content += line(
        x + 15, y + 77,
        x + w - 15, y + 77,
        color, 0.5
    )

    content += status_led(
        x + w - 17,
        y + 20,
        color
    )

    return fade_in(content, delay)


def generate_cards(stats):

    cards = [
        ("COMMITS", stats["commits"], GREEN),

        ("REPOSITORIOS",
         stats["repositorios"], "#60A5FA"),

        ("ESTRELLAS",
         stats["estrellas"], "#FBBF24"),

        ("CONTRIBUCIONES",
         stats["contribuciones"], "#A78BFA"),

        ("PULL REQUESTS",
         stats["pull_requests"], "#F472B6"),

        ("ISSUES",
         stats["issues"], "#22D3EE")
    ]

    content = ""

    for i, (label, value, color) in enumerate(cards):

        x = 25 + (i % 3) * 287
        y = 115 + (i // 3) * 101

        content += stat_card(
            x, y,
            label, value,
            color,
            i * 0.2
        )

    return content

# GRÁFICO DE ACTIVIDAD MENSUAL #

def monthly_chart(activity):

    x, y = 25, 365
    w, h = 520, 200

    content = rect(
        x, y, w, h,
        PANEL, BORDER
    )

    content += text(
        x + 17, y + 25,
        "ACTIVIDAD MENSUAL",
        WHITE, 12
    )

    activity = activity[-13:]

    if not activity:

        content += text(
            x + w / 2, y + 100,
            "Sin actividad registrada",
            MUTED, 13, "middle"
        )

        return content

    maximum = max(
        1,
        max(
            item["contribuciones"]
            for item in activity
        )
    )

    chart_x = x + 20
    chart_width = w - 40
    chart_height = 110
    baseline = y + 165

    for i in range(4):

        grid_y = baseline - i * chart_height / 3

        content += line(
            chart_x, grid_y,
            x + w - 20, grid_y,
            BORDER, 0.7
        )

    slot = chart_width / len(activity)
    bar_width = min(26, slot * 0.65)

    for i, item in enumerate(activity):

        value = item["contribuciones"]

        bar_height = (
            value / maximum
        ) * chart_height

        bar_x = (
            chart_x + i * slot
            + (slot - bar_width) / 2
        )

        bar_y = baseline - bar_height

        month = int(item["mes"][5:7])
        year = item["mes"][2:4]

        label = MONTHS[month - 1]

        content += f"""
        <rect x="{bar_x}"
              y="{bar_y}"
              width="{bar_width}"
              height="{bar_height}"
              rx="3"
              fill="url(#barGradient)">

            <animate attributeName="height"
                     from="0"
                     to="{bar_height}"
                     begin="{1 + i * 0.08}s"
                     dur="0.8s"
                     fill="freeze"/>

            <animate attributeName="y"
                     from="{baseline}"
                     to="{bar_y}"
                     begin="{1 + i * 0.08}s"
                     dur="0.8s"
                     fill="freeze"/>

        </rect>
        """

        content += text(
            bar_x + bar_width / 2,
            bar_y - 6,
            value,
            GREEN, 9, "middle"
        )

        content += text(
            bar_x + bar_width / 2,
            baseline + 14,
            label,
            MUTED, 9, "middle"
        )

        content += text(
            bar_x + bar_width / 2,
            baseline + 25,
            year,
            MUTED, 8, "middle"
        )

    return fade_in(content, 0.8)

# DISTRIBUCIÓN DE LENGUAJES #

def languages_chart(languages):

    x, y = 557, 365
    w, h = 318, 200

    content = rect(
        x, y, w, h,
        PANEL, BORDER
    )

    content += text(
        x + 17, y + 25,
        "LENGUAJES UTILIZADOS",
        WHITE, 12
    )

    if not languages:

        content += text(
            x + w / 2, y + 100,
            "Sin datos disponibles",
            MUTED, 12, "middle"
        )

        return content

    for i, language in enumerate(languages[:5]):

        name = language["nombre"]
        percentage = language["porcentaje"]
        color = language["color"]

        row_y = y + 48 + i * 30

        content += text(
            x + 17, row_y,
            name, WHITE, 11
        )

        content += text(
            x + w - 17, row_y,
            f"{percentage:.1f}%",
            color, 11, "end"
        )

        bar_width = w - 34

        filled = (
            bar_width * percentage / 100
        )

        content += rect(
            x + 17, row_y + 7,
            bar_width, 6,
            BORDER, radius=3
        )

        content += f"""
        <rect x="{x + 17}"
              y="{row_y + 7}"
              width="{filled}"
              height="6"
              rx="3"
              fill="{color}">

            <animate attributeName="width"
                     from="0"
                     to="{filled}"
                     begin="{1.2 + i * 0.2}s"
                     dur="1.2s"
                     fill="freeze"/>

        </rect>
        """

    return fade_in(content, 0.8)

# RACHAS DE CONTRIBUCIONES #

def streak_card(x, y, label, value, color):

    w = 276
    h = 75

    content = rect(x, y, w, h)

    content += animated_border(
        x, y, w, h, color
    )

    content += text(
        x + w / 2,
        y + 34,
        value,
        color, 26,
        "middle", "bold"
    )

    content += text(
        x + w / 2,
        y + 57,
        label,
        MUTED, 11,
        "middle"
    )

    return fade_in(content, 1.5)


def generate_streaks(data):

    stats = data["estadisticas"]
    streaks = data["rachas"]

    cards = [

        (
            "CONTRIBUCIONES",
            stats["contribuciones"],
            "#A78BFA"
        ),

        (
            "RACHA ACTUAL",
            f"{streaks['actual']} días",
            GREEN
        ),

        (
            "RACHA MÁS LARGA",
            f"{streaks['mas_larga']} días",
            "#FBBF24"
        )
    ]

    content = ""

    for i, (label, value, color) in enumerate(cards):

        content += streak_card(
            25 + i * 287,
            580,
            label, value, color
        )

    return content

# FOOTER #

def footer(data):

    updated = data["actualizado"][:10]

    content = line(
        25, 670, 875, 670
    )

    content += f"""
    <rect x="25" y="669"
          width="120" height="2"
          rx="1"
          fill="url(#lightGradient)">

        <animate attributeName="x"
                 values="25;755;25"
                 dur="8s"
                 repeatCount="indefinite"/>

    </rect>
    """

    content += status_led(30, 685)

    content += text(
        43, 689,
        "EVOLUCIÓN CONSTANTE",
        GREEN, 11
    )

    content += text(
        875, 689,
        f"ACTUALIZADO: {updated} UTC",
        MUTED, 10, "end"
    )

    period = data["periodo"]

    content += text(
        450, 703,
        f"Período: {period['inicio']} / {period['fin']}",
        MUTED, 9, "middle"
    )

    return content

# GENERAR SVG COMPLETO #

def generate_svg(data):

    return f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="{WIDTH}"
     height="{HEIGHT}"
     viewBox="0 0 {WIDTH} {HEIGHT}"
     role="img"
     aria-labelledby="svg-title">

    <title id="svg-title">
        Ultimate GitHub Analytics - Elian Ramos
    </title>

    <defs>

        <linearGradient id="barGradient"
                        x1="0%" y1="100%"
                        x2="0%" y2="0%">

            <stop offset="0%"
                  stop-color="#064E3B"/>

            <stop offset="100%"
                  stop-color="#34D399"/>

        </linearGradient>

        <linearGradient id="lightGradient">

            <stop offset="0%"
                  stop-color="#34D399"
                  stop-opacity="0"/>

            <stop offset="50%"
                  stop-color="#34D399"/>

            <stop offset="100%"
                  stop-color="#34D399"
                  stop-opacity="0"/>

        </linearGradient>

    </defs>

    {rect(1, 1, WIDTH - 2, HEIGHT - 2,
          BG, BORDER, 12)}

    {header()}

    {generate_cards(data["estadisticas"])}

    {terminal_command(
        25, 344,
        "$ github --activity",
        "command-activity"
    )}

    {monthly_chart(data["actividad_mensual"])}

    {languages_chart(data["lenguajes"])}

    {generate_streaks(data)}

    {footer(data)}

</svg>
"""

# EJECUCIÓN PRINCIPAL #

def main():

    print("=" * 45)
    print("ULTIMATE GITHUB ANALYTICS")
    print("=" * 45)

    if not INPUT.exists():

        raise FileNotFoundError(
            "No se encontró github_stats.json. "
            "Ejecuta primero github_api.py."
        )

    print("Cargando estadísticas...")

    data = json.loads(
        INPUT.read_text(encoding="utf-8")
    )

    print("Generando dashboard animado...")

    svg = generate_svg(data)

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    temporary = OUTPUT.with_suffix(".tmp")

    temporary.write_text(
        svg,
        encoding="utf-8"
    )

    temporary.replace(OUTPUT)

    print("Dashboard generado correctamente.")
    print(f"Archivo: {OUTPUT}")


if __name__ == "__main__":

    main()


# IMPORTACIONES #

import json
import math
import textwrap
from pathlib import Path
from html import escape

# CONFIGURACIÓN GENERAL

ROOT = Path(__file__).resolve().parents[1]

DATA = ROOT / "data/projects.json"
OUTPUT = ROOT / "assets/projects.svg"
README = ROOT / "README.md"

WIDTH = 900
MARGIN = 25
GAP = 11

BACKGROUND = "#0D1117"
SURFACE = "#161B22"
BORDER = "#334155"
WHITE = "#F1F5F9"
GRAY = "#94A3B8"
GREEN = "#34D399"

FONT = "Arial, sans-serif"
MONO = "Consolas, monospace"

START_MARKER = "<!-- PROJECTS:START -->"
END_MARKER = "<!-- PROJECTS:END -->"

# FUNCIONES AUXILIARES #

def safe(value):
    return escape(str(value), quote=True)


def text(x, y, content, size=14,
         color=WHITE, weight="normal",
         anchor="start", font=FONT):

    return f'''
    <text x="{x}" y="{y}"
          fill="{color}"
          font-size="{size}"
          font-weight="{weight}"
          text-anchor="{anchor}"
          font-family="{font}">
        {safe(content)}
    </text>
    '''


def rect(x, y, width, height,
         fill=SURFACE, stroke="none",
         radius=8, opacity=1):

    return f'''
    <rect x="{x}" y="{y}"
          width="{width}" height="{height}"
          rx="{radius}"
          fill="{fill}"
          stroke="{stroke}"
          opacity="{opacity}"/>
    '''


def line(x1, y1, x2, y2, color=BORDER):

    return f'''
    <line x1="{x1}" y1="{y1}"
          x2="{x2}" y2="{y2}"
          stroke="{color}"/>
    '''


def wrapped_text(x, y, content, limit,
                 size=13, color=GRAY,
                 max_lines=2):

    lines = textwrap.wrap(
        content,
        width=limit
    )

    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1][:limit - 1] + "…"

    result = ""

    for i, value in enumerate(lines):

        result += text(
            x,
            y + i * (size + 5),
            value,
            size,
            color
        )

    return result


# ANIMACIONES #

def animated_border(x, y, width,
                    height, color):

    return f'''
    <rect x="{x}" y="{y}"
          width="{width}"
          height="{height}"
          rx="10"
          fill="none"
          stroke="{color}"
          stroke-width="1.2">

        <animate
            attributeName="stroke-opacity"
            values=".35;1;.35"
            dur="4s"
            repeatCount="indefinite"/>

    </rect>
    '''

def status_led(x, y, color):

    return f'''
    <circle cx="{x}" cy="{y}"
            r="4" fill="{color}">

        <animate
            attributeName="opacity"
            values="1;.25;1"
            dur="2s"
            repeatCount="indefinite"/>

    </circle>
    '''

def fade_in(delay):

    return f'''
    <animate
        attributeName="opacity"
        from="0"
        to="1"
        begin="{delay}s"
        dur=".8s"
        fill="freeze"/>
    '''

def terminal_command(x, y, command, uid):

    width = len(command) * 8.5

    return f'''
    <defs>
        <clipPath id="typing-{uid}">
            <rect x="{x}" y="{y - 18}"
                  width="0" height="25">

                <animate
                    attributeName="width"
                    values="0;{width};{width}"
                    keyTimes="0;.2;1"
                    dur="10s"
                    repeatCount="indefinite"/>

            </rect>
        </clipPath>
    </defs>

    <g clip-path="url(#typing-{uid})">

        {text(x, y, command, 14,
              GREEN, font=MONO)}

    </g>

    <rect x="{x + width + 3}"
          y="{y - 13}"
          width="7" height="15"
          fill="{GREEN}">

        <animate
            attributeName="opacity"
            values="1;0;1"
            dur="1s"
            repeatCount="indefinite"/>

    </rect>
    '''

# ETIQUETAS DE TECNOLOGÍAS #

def technology_tags(technologies, x, y,
                    max_width, color):

    result = ""
    current_x = x
    current_y = y

    for technology in technologies:

        width = min(
            max_width,
            max(55, len(technology) * 7 + 22)
        )

        if current_x + width > x + max_width:

            current_x = x
            current_y += 31

        result += f'''
        <rect x="{current_x}"
              y="{current_y}"
              width="{width}"
              height="25"
              rx="5"
              fill="{color}"
              fill-opacity=".10"
              stroke="{color}"
              stroke-opacity=".30"/>
        '''

        label = technology

        if len(label) * 7 + 22 > width:
            label = label[:max(1, int((width - 22) / 7))] + "…"

        result += text(
            current_x + width / 2,
            current_y + 17,
            label,
            11,
            color,
            anchor="middle"
        )

        current_x += width + 8

    return result

def tag_rows(technologies, max_width):

    rows = 1
    used = 0

    for technology in technologies:

        width = min(
            max_width,
            max(55, len(technology) * 7 + 22)
        )

        if used + width > max_width:
            rows += 1
            used = 0

        used += width + 8

    return rows

# TARJETA DEL PROYECTO DESTACADO #

def featured_card(project, y, index):

    color = project["color"]
    name = project["nombre"]
    technologies = project["tecnologias"]

    width = 850

    height = 222 + (
        tag_rows(technologies, 810) - 1
    ) * 31

    svg = f'''
    <g opacity="1">

        {fade_in(.3 + index * .15)}

        <defs>

            <linearGradient id="hero-{index}"
                            x1="0" y1="0"
                            x2="1" y2="1">

                <stop offset="0"
                      stop-color="{color}"
                      stop-opacity=".13"/>

                <stop offset="1"
                      stop-color="{SURFACE}"/>

            </linearGradient>

        </defs>

        {rect(25, y, width, height)}

        {rect(25, y, width, height,
              f"url(#hero-{index})")}

        {animated_border(
            25, y, width, height, color
        )}

        <path d="M25 {y + 37}
                 V{y + 10}
                 Q25 {y} 35 {y}
                 H90"
              stroke="{color}"
              stroke-width="2.5"
              fill="none"/>

        {text(45, y + 26,
              "$ cd ./" + name,
              12, color, font=MONO)}

        {rect(680, y + 13, 175, 24,
              color, opacity=.12)}

        {status_led(694, y + 25, color)}

        {text(706, y + 29,
              project["estado"].upper(),
              10, color)}

        {text(45, y + 77,
              name, 40, WHITE, "bold")}

        {text(45, y + 103,
              project["tipo"].upper()
              + " / PROYECTO PRINCIPAL",
              12, color)}

        {wrapped_text(
            45, y + 133,
            project["descripcion"],
            85, 13, WHITE, 1
        )}

        {wrapped_text(
            45, y + 153,
            project["detalle"],
            85, 12, GRAY, 2
        )}

        <g opacity=".5">

            {text(730, y + 121,
                  "</>", 65,
                  color, font=MONO)}

            <animate
                attributeName="opacity"
                values=".25;.75;.25"
                dur="4s"
                repeatCount="indefinite"/>

        </g>

        {technology_tags(
            technologies,
            45, y + 176,
            810, color
        )}

    </g>
    '''

    return svg, height

# TARJETAS SECUNDARIAS #

def project_card(project, x, y,
                 width, height, index):

    color = project["color"]

    name_size = min(
        23,
        max(12, int((width - 32) /
                    max(1, len(project["nombre"])) * 1.5))
    )

    description_limit = max(
        15, int((width - 32) / 7)
    )

    visibility = (
        "REPOSITORIO PÚBLICO"
        if project["publico"]
        else "REPOSITORIO PRIVADO"
    )

    svg = f'''
    <g opacity="1">

        {fade_in(.6 + index * .18)}

        {rect(x, y, width, height)}

        {animated_border(
            x, y, width, height, color
        )}

        <path d="M{x} {y + 30}
                 V{y + 9}
                 Q{x} {y} {x + 9} {y}
                 H{x + 45}"
              stroke="{color}"
              stroke-width="2"
              fill="none"/>

        {text(x + 16, y + 25,
              f"PROJECT_{index:02d}",
              11, color, font=MONO)}

        {text(x + 16, y + 61,
              project["nombre"],
              name_size, WHITE, "bold")}

        {wrapped_text(
            x + 16, y + 88,
            project["descripcion"],
            description_limit,
            13, WHITE, 2
        )}

        {wrapped_text(
            x + 16, y + 126,
            project["detalle"],
            description_limit,
            12, GRAY, 2
        )}

        {technology_tags(
            project["tecnologias"],
            x + 16, y + 163,
            width - 32, color
        )}

        {line(
            x + 16, y + height - 62,
            x + width - 16, y + height - 62
        )}

        {text(
            x + 16, y + height - 43,
            project["estado"].upper(),
            10, color, font=MONO
        )}

        {status_led(
            x + 21, y + height - 20, color
        )}

        {text(
            x + 32, y + height - 16,
            visibility,
            10, GRAY, font=MONO
        )}

    </g>
    '''

    return svg

# GENERADOR PRINCIPAL DEL SVG #

def generate_svg(projects):

    featured = [
        p for p in projects
        if p.get("destacado", False)
    ]

    secondary = [
        p for p in projects
        if not p.get("destacado", False)
    ]

    developing = sum(
        p["estado"].lower() == "en desarrollo"
        for p in projects
    )

    content = ""

    # ENCABEZADO EN LA TERMINAL #

    content += rect(
        2, 2, 896, 40,
        SURFACE, radius=12
    )

    for i, color in enumerate(
        ["#F87171", "#FBBF24", GREEN]
    ):

        content += f'''
        <circle cx="{23 + i * 21}"
                cy="21" r="5.5"
                fill="{color}"/>
        '''

    content += text(
        450, 25,
        "elian@github: ~/projects",
        13, GRAY,
        anchor="middle",
        font=MONO
    )

    content += text(
        875, 25,
        "PROJECT TERMINAL",
        10, "#64748B",
        anchor="end"
    )

    content += terminal_command(
        25, 69,
        "$ ls --projects",
        "header"
    )

    content += text(
        25, 91,
        f"{len(projects)} proyectos encontrados"
        f" · {developing} en desarrollo",
        11, GRAY, font=MONO
    )

    y = 111
    index = 1

    # PROYECTOS DESTACADOS #

    for project in featured:

        card, height = featured_card(
            project, y, index
        )

        content += card
        y += height + 15
        index += 1

    # PROYECTOS SECUNDARIOS #

    if secondary:

        y += 17

        content += terminal_command(
            25, y,
            "$ ls ./repositories",
            "repositories"
        )

        content += text(
            875, y,
            "OTROS PROYECTOS",
            11, "#64748B",
            anchor="end"
        )

        y += 20

        columns = 3

        for start in range(
            0, len(secondary), columns
        ):

            row = secondary[
                start:start + columns
            ]

            width = (
                850 - GAP * (len(row) - 1)
            ) / len(row)

            height = max(
                260 + (
                    tag_rows(
                        p["tecnologias"],
                        width - 32
                    ) - 1
                ) * 31
                for p in row
            )

            for i, project in enumerate(row):

                x = MARGIN + i * (width + GAP)

                content += project_card(
                    project,
                    x, y,
                    width, height,
                    index
                )

                index += 1

            y += height + 15

    # FOOTER #

    footer_y = y + 5

    content += line(
        25, footer_y,
        875, footer_y
    )

    content += status_led(
        30, footer_y + 22,
        GREEN
    )

    content += text(
        43, footer_y + 26,
        "CONSTRUYENDO NUEVAS SOLUCIONES",
        11, GREEN, font=MONO
    )

    content += text(
        875, footer_y + 26,
        "PROJECTS / ER",
        11, "#64748B",
        anchor="end"
    )

    content += f'''
    <rect x="25" y="{footer_y}"
          width="100" height="1.5"
          fill="{GREEN}" opacity=".8">

        <animate
            attributeName="x"
            values="25;775;25"
            dur="6s"
            repeatCount="indefinite"/>

    </rect>
    '''

    height = footer_y + 45

    # CONSTRUIR EL FINAL DEL SVJ #

    return f'''<?xml version="1.0" encoding="UTF-8"?>

    <svg xmlns="http://www.w3.org/2000/svg"
         width="{WIDTH}"
         height="{height}"
         viewBox="0 0 {WIDTH} {height}">

        <title>Proyectos de Elian Ramos</title>

        <desc>
            Terminal futurista de proyectos
            de desarrollo de software.
        </desc>

        {rect(
            1, 1, WIDTH - 2, height - 2,
            BACKGROUND, BORDER, 13
        )}

        {content}

    </svg>
    '''

# ACTUALIZAR ENLACES DEL README #

def update_readme(projects):

    if not README.exists():

        print("README.md no encontrado.")
        return

    content = README.read_text(
        encoding="utf-8"
    )

    if (
        START_MARKER not in content
        or END_MARKER not in content
    ):

        print(
            "Marcadores de proyectos "
            "no encontrados en README.md."
        )

        return

    links = [
        "",
        "### Repositorios",
        "",
        "| Proyecto | Acceso |",
        "|---|---|"
    ]

    for project in projects:

        name = project["nombre"]

        if not project["publico"]:

            links.append(
                f"| {name} | "
                "Repositorio privado |"
            )

            continue

        repositories = project.get(
            "repositorios", []
        )

        urls = [
            f"[{repo['nombre']}]({repo['url']})"
            for repo in repositories
        ]

        access = (
            " · ".join(urls)
            if urls
            else "Próximamente"
        )

        links.append(
            f"| {name} | {access} |"
        )

    links.append("")

    new_section = "\n".join(links)

    before, rest = content.split(
        START_MARKER, 1
    )

    _, after = rest.split(
        END_MARKER, 1
    )

    updated = (
        before
        + START_MARKER
        + "\n"
        + new_section
        + "\n"
        + END_MARKER
        + after
    )

    README.write_text(
        updated,
        encoding="utf-8"
    )

    print("README.md actualizado correctamente.")

# EJECUCIÓN DEL PROGRAMA #

def main():

    data = json.loads(
        DATA.read_text(encoding="utf-8")
    )

    projects = data["proyectos"]

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    svg = generate_svg(projects)

    OUTPUT.write_text(
        svg,
        encoding="utf-8"
    )

    print("SVG generado correctamente.")
    print(f"Proyectos: {len(projects)}")
    print(f"Archivo: {OUTPUT}")

    update_readme(projects)


if __name__ == "__main__":

    main()

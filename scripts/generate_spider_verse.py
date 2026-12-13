
# IMPORT #

import json
import random
from pathlib import Path
from html import escape

# CONFIGURACIÓN GENERAL #

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data" / "github_stats.json"
OUTPUT = ROOT / "assets" / "spider-verse.svg"

WIDTH = 900
HEIGHT = 420

DURATION = 26

BG = "#0D1117"
PANEL = "#161B22"

RED = "#EF233C"
BLACK = "#101218"
WHITE = "#F1F5F9"
GREEN = "#34D399"
YELLOW = "#FACC15"

FONT = "Consolas, monospace"

# PERSONAJE VECTORIAL #

def miles_morales():

    return """
    <g id="miles-character"
       stroke-linejoin="round"
       stroke-linecap="round">

        <!-- Pierna izquierda -->

        <path d="M-13 28
                 L-26 57
                 L-36 84"
              fill="none"
              stroke="#08090D"
              stroke-width="17"/>

        <path d="M-13 28
                 L-26 57
                 L-36 84"
              fill="none"
              stroke="#252936"
              stroke-width="10"/>

        <!-- Pierna derecha -->

        <path d="M13 28
                 L29 54
                 L20 84"
              fill="none"
              stroke="#08090D"
              stroke-width="17"/>

        <path d="M13 28
                 L29 54
                 L20 84"
              fill="none"
              stroke="#252936"
              stroke-width="10"/>

        <!-- Botas -->

        <path d="M-37 79 L-48 90 L-28 90"
              fill="none"
              stroke="#EF233C"
              stroke-width="8"/>

        <path d="M20 79 L16 90 L34 90"
              fill="none"
              stroke="#EF233C"
              stroke-width="8"/>

        <!-- Brazo izquierdo -->

        <g transform="translate(-21,-18)">

            <path d="M0 0 L-23 19 L-39 3"
                  fill="none"
                  stroke="#101218"
                  stroke-width="15"/>

            <path d="M-23 19 L-39 3"
                  fill="none"
                  stroke="#EF233C"
                  stroke-width="7"/>

            <animateTransform
                attributeName="transform"
                type="rotate"
                values="-12 -21 -18;
                         12 -21 -18;
                        -12 -21 -18"
                dur="2s"
                additive="sum"
                repeatCount="indefinite"/>

        </g>

        <!-- Brazo derecho -->

        <g transform="translate(21,-18)">

            <path d="M0 0 L24 -21 L39 -47"
                  fill="none"
                  stroke="#101218"
                  stroke-width="15"/>

            <path d="M24 -21 L39 -47"
                  fill="none"
                  stroke="#EF233C"
                  stroke-width="7"/>

            <animateTransform
                attributeName="transform"
                type="rotate"
                values="0;12;0"
                dur="2s"
                additive="sum"
                repeatCount="indefinite"/>

        </g>

        <!-- Torso -->

        <path d="M-23 -23
                 Q0 -34 23 -23
                 L16 30
                 Q0 40 -16 30 Z"
              fill="#101218"
              stroke="#EF233C"
              stroke-width="2"/>

        <!-- Sombras de cómic -->

        <path d="M-23 -23
                 L-7 -17
                 L-10 28
                 L-16 30 Z"
              fill="#292D39"/>

        <!-- Símbolo de araña -->

        <g fill="#EF233C"
           stroke="#EF233C"
           stroke-width="2.5">

            <ellipse cx="0" cy="-4"
                     rx="4" ry="9"/>

            <circle cx="0" cy="-14" r="3"/>

            <path d="M-3 -10 L-11 -18 L-16 -14
                     M3 -10 L11 -18 L16 -14

                     M-4 -5 L-14 -9 L-18 -3
                     M4 -5 L14 -9 L18 -3

                     M-4 0 L-13 5 L-16 13
                     M4 0 L13 5 L16 13

                     M-3 4 L-8 14 L-8 21
                     M3 4 L8 14 L8 21"
                  fill="none"/>

        </g>

        <!-- Cabeza -->

        <ellipse cx="0" cy="-46"
                 rx="23" ry="27"
                 fill="#101218"
                 stroke="#EF233C"
                 stroke-width="2"/>

        <!-- Patrón de telaraña -->

        <g stroke="#EF233C"
           stroke-width="0.7"
           opacity="0.5"
           fill="none">

            <path d="M0 -73 L0 -19
                     M-20 -61 L20 -31
                     M20 -61 L-20 -31"/>

            <path d="M-20 -58 Q0 -45 20 -58
                     M-23 -45 Q0 -30 23 -45
                     M-17 -32 Q0 -22 17 -32"/>

        </g>

        <!-- Ojo izquierdo -->

        <path d="M-19 -53
                 Q-12 -56 -4 -43
                 Q-15 -35 -19 -53 Z"
              fill="#F1F5F9"
              stroke="#EF233C"
              stroke-width="2"/>

        <!-- Ojo derecho -->

        <path d="M19 -53
                 Q12 -56 4 -43
                 Q15 -35 19 -53 Z"
              fill="#F1F5F9"
              stroke="#EF233C"
              stroke-width="2"/>

    </g>
    """

# EFECTOS VISUALES SPIDER-VERSE #

def comic_effects():

    return """
    <defs>

        <!-- Trama de puntos de cómic -->

        <pattern id="comicDots"
                 width="6"
                 height="6"
                 patternUnits="userSpaceOnUse">

            <circle cx="2" cy="2"
                    r="1"
                    fill="#EF233C"
                    opacity="0.18"/>

        </pattern>

        <!-- Resplandor rojo -->

        <filter id="redGlow"
                x="-50%" y="-50%"
                width="200%" height="200%">

            <feGaussianBlur
                stdDeviation="2"
                result="blur"/>

            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>

        </filter>

        <!-- Energía bioeléctrica -->

        <filter id="venomGlow"
                x="-50%" y="-50%"
                width="200%" height="200%">

            <feGaussianBlur
                stdDeviation="3"
                result="blur"/>

            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>

        </filter>

        <!-- Fondo del escenario -->

        <linearGradient id="spiderBackground"
                        x1="0%" y1="0%"
                        x2="100%" y2="100%">

            <stop offset="0%"
                  stop-color="#0D1117"/>

            <stop offset="60%"
                  stop-color="#16121C"/>

            <stop offset="100%"
                  stop-color="#200C16"/>

        </linearGradient>

    </defs>
    """

# ANIMACIONES DE MILES MORALES

def animated_miles():

    return f"""
    <g>

        <!-- Movimiento por el escenario -->

        <animateTransform
            attributeName="transform"
            type="translate"
            values="
                100 -90;
                210 120;
                340 165;
                560 110;
                730 165;
                450 165;
                450 165;
                450 165;
                650 155;
                650 155;
                450 165;
                100 -90"
            keyTimes="
                0;0.08;0.153846;
                0.27;0.384615;
                0.43;0.538462;
                0.692308;0.73;
                0.884615;0.95;1"
            dur="26s"
            repeatCount="indefinite"/>

        <!-- Rotación del personaje -->

        <g>

            <animateTransform
                attributeName="transform"
                type="rotate"
                values="
                    -35;25;-20;20;
                    -15;0;0;0;
                    180;180;0;-35"
                keyTimes="
                    0;0.08;0.153846;
                    0.27;0.384615;
                    0.43;0.538462;
                    0.692308;0.73;
                    0.884615;0.95;1"
                dur="26s"
                repeatCount="indefinite"/>

            <!-- Escala y camuflaje -->

            <g transform="scale(0.85)">

                <g opacity="1">

                    <animate
                        attributeName="opacity"
                        values="1;1;0.08;0.08;1;1"
                        keyTimes="
                            0;0.538462;0.59;
                            0.65;0.692308;1"
                        dur="26s"
                        repeatCount="indefinite"/>

                    {miles_morales()}

                </g>

                {venom_power()}

                {glitch_effect()}

            </g>

        </g>

    </g>
    """

# TELARAÑAS ANIMADAS #

def animated_web():

    return """
    <g stroke="#E2E8F0"
       stroke-width="1.4"
       fill="none"
       opacity="0">

        <animate
            attributeName="opacity"
            values="0;1;1;0;0"
            keyTimes="0;0.153846;0.36;0.384615;1"
            calcMode="discrete"
            dur="26s"
            repeatCount="indefinite"/>

        <line x1="450" y1="43"
              x2="400" y2="110">

            <animate
                attributeName="x2"
                values="400;400;580;770;770"
                keyTimes="0;0.153846;0.27;0.384615;1"
                dur="26s"
                repeatCount="indefinite"/>

            <animate
                attributeName="y2"
                values="110;110;50;110;110"
                keyTimes="0;0.153846;0.27;0.384615;1"
                dur="26s"
                repeatCount="indefinite"/>

        </line>

    </g>

    <!-- Telaraña para Spider Hang -->

    <line x1="650" y1="43"
          x2="650" y2="100"
          stroke="#E2E8F0"
          stroke-width="1.5"
          opacity="0">

        <animate
            attributeName="opacity"
            values="0;1;0;0"
            keyTimes="0;0.73;0.884615;1"
            calcMode="discrete"
            dur="26s"
            repeatCount="indefinite"/>

    </line>
    """

# VENOM POWER #

def venom_power():

    return """
    <g opacity="0"
       fill="none"
       stroke="#FACC15"
       stroke-linecap="round"
       filter="url(#venomGlow)">

        <animate
            attributeName="opacity"
            values="0;0;1;0.3;1;0;0"
            keyTimes="
                0;0.384615;0.41;
                0.46;0.51;0.538462;1"
            dur="26s"
            repeatCount="indefinite"/>

        <path d="M-30 -60 L-50 -30
                 L-35 -15 L-65 10"
              stroke-width="3"/>

        <path d="M35 -50 L55 -25
                 L40 0 L70 25"
              stroke-width="3"/>

        <path d="M-20 30 L-45 50
                 L-20 65 L-40 95"
              stroke-width="2"/>

        <path d="M20 25 L45 45
                 L25 65 L45 95"
              stroke-width="2"/>

        <circle cx="0" cy="0"
                r="65"
                stroke-width="2"
                opacity="0.5">

            <animate
                attributeName="r"
                values="40;90;40"
                dur="1s"
                repeatCount="indefinite"/>

        </circle>

    </g>
    """

# GLITCH DE CÓMIC #

def glitch_effect():

    content = ""

    for i in range(9):

        x = -55 + (i % 3) * 12
        y = -65 + i * 17

        color = (
            "#EF233C"
            if i % 2 == 0
            else "#60A5FA"
        )

        content += f"""
        <rect x="{x}" y="{y}"
              width="{45 + i * 3}"
              height="4"
              fill="{color}">

            <animateTransform
                attributeName="transform"
                type="translate"
                values="-12 0;10 0;-5 0;-12 0"
                dur="{0.2 + i * 0.03}s"
                repeatCount="indefinite"/>

        </rect>
        """

    return f"""
    <g opacity="0">

        <animate
            attributeName="opacity"
            values="0;0.75;0"
            keyTimes="0;0.884615;1"
            calcMode="discrete"
            dur="26s"
            repeatCount="indefinite"/>

        {content}

    </g>
    """

# CALENDARIO DE CONTRIBUCIONES #

def contribution_color(count, maximum):

    if count == 0:
        return "#21262D"

    ratio = count / max(1, maximum)

    if ratio <= 0.25:
        return "#4C1524"

    if ratio <= 0.50:
        return "#8B1D35"

    if ratio <= 0.75:
        return "#EF233C"

    return "#FF647C"


def contribution_calendar(days):

    if not days:

        return """
        <text x="450" y="330"
              fill="#94A3B8"
              text-anchor="middle">
            Sin contribuciones disponibles
        </text>
        """

    maximum = max(
        day["contribuciones"]
        for day in days
    )

    weeks = max(
        day["semana"]
        for day in days
    ) + 1

    start_x = 48
    start_y = 282

    step = min(15, 825 / weeks)
    cell_size = step - 3

    content = ""

    months = [
        "Ene", "Feb", "Mar", "Abr",
        "May", "Jun", "Jul", "Ago",
        "Sep", "Oct", "Nov", "Dic"
    ]

    previous_month = None

    for day in days:

        week = day["semana"]
        weekday = day["dia"]
        count = day["contribuciones"]
        date = day["fecha"]

        x = start_x + week * step
        y = start_y + weekday * 14

        color = contribution_color(
            count,
            maximum
        )

        month = date[:7]

        if month != previous_month:

            month_number = int(date[5:7])

            content += f"""
            <text x="{x}" y="271"
                  fill="#94A3B8"
                  font-family="{FONT}"
                  font-size="10">

                {months[month_number - 1]}

            </text>
            """

            previous_month = month

        content += f"""
        <rect x="{x}" y="{y}"
              width="{cell_size}"
              height="11"
              rx="2"
              fill="{color}">

            <title>
                {escape(date)}:
                {count} contribuciones
            </title>

        </rect>
        """

    labels = {
        1: "Lun",
        3: "Mié",
        5: "Vie"
    }

    for index, label in labels.items():

        y = start_y + index * 14 + 9

        content += f"""
        <text x="12" y="{y}"
              fill="#94A3B8"
              font-family="{FONT}"
              font-size="9">

            {label}

        </text>
        """

    return content

# INDICADOR DE ANIMACIÓN ACTUAL #

def animation_indicator():

    animations = [
        ("LEAP OF FAITH", 0, 4),
        ("WEB SWING", 4, 10),
        ("VENOM POWER", 10, 14),
        ("CAMUFLAJE", 14, 18),
        ("SPIDER HANG", 18, 23),
        ("GLITCH EFFECT", 23, 26)
    ]

    content = ""

    for name, start, end in animations:

        times = sorted(set([
            0,
            start / 26,
            end / 26,
            1
        ]))

        values = [
            "1" if start <= t * 26 < end else "0"
            for t in times
        ]

        key_times = ";".join(
            str(round(t, 6))
            for t in times
        )

        opacity_values = ";".join(values)

        color = (
            "#FACC15"
            if name == "VENOM POWER"
            else "#EF233C"
        )

        content += f"""
        <text x="875" y="72"
              text-anchor="end"
              font-family="{FONT}"
              font-size="12"
              fill="{color}"
              opacity="{values[0]}">

            {name}

            <animate
                attributeName="opacity"
                values="{opacity_values}"
                keyTimes="{key_times}"
                calcMode="discrete"
                dur="26s"
                repeatCount="indefinite"/>

        </text>
        """

    return content

# GENERADOR SPIDER-VERSE #

def generate_svg(data):

    total = data["estadisticas"]["contribuciones"]

    days = data["calendario"]

    return f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="900"
     height="440"
     viewBox="0 0 900 440"
     role="img"
     aria-labelledby="title">

    <title id="title">
        Spider-Verse Contributions - Elian Ramos
    </title>

    {comic_effects()}

    <defs>

        <clipPath id="sceneClip">

            <rect x="2" y="43"
                  width="896" height="207"/>

        </clipPath>

    </defs>

    <!-- Fondo -->

    <rect x="1" y="1"
          width="898" height="438"
          rx="12"
          fill="url(#spiderBackground)"
          stroke="#EF233C"
          stroke-opacity="0.5"/>

    <rect x="10" y="45"
          width="880" height="380"
          fill="url(#comicDots)"/>

    <!-- Encabezado terminal -->

    <rect x="2" y="2"
          width="896" height="40"
          rx="10"
          fill="#161B22"/>

    <circle cx="23" cy="22"
            r="5" fill="#F87171"/>

    <circle cx="44" cy="22"
            r="5" fill="#FBBF24"/>

    <circle cx="65" cy="22"
            r="5" fill="#34D399"/>

    <text x="450" y="26"
          fill="#94A3B8"
          font-family="{FONT}"
          font-size="13"
          text-anchor="middle">

        elian@github: ~/spider-verse

    </text>

    <!-- Comando -->

    <text x="25" y="72"
          fill="#EF233C"
          font-family="{FONT}"
          font-size="14">

        $ github --spider-verse

    </text>

    {animation_indicator()}

    <!-- Escenario animado -->

    <g clip-path="url(#sceneClip)">

        {animated_web()}

        {animated_miles()}

    </g>

    <!-- Separador -->

    <line x1="25" y1="250"
          x2="875" y2="250"
          stroke="#EF233C"
          stroke-opacity="0.4"/>

    <!-- Calendario real -->

    {contribution_calendar(days)}

    <!-- Total de contribuciones -->

    <text x="25" y="397"
          fill="#F1F5F9"
          font-family="{FONT}"
          font-size="12">

        {total} CONTRIBUCIONES

    </text>

    <!-- Footer -->

    <line x1="25" y1="408"
          x2="875" y2="408"
          stroke="#334155"/>

    <circle cx="30" cy="423"
            r="4" fill="#EF233C">

        <animate
            attributeName="opacity"
            values="1;0.3;1"
            dur="2s"
            repeatCount="indefinite"/>

    </circle>

    <text x="43" y="427"
          fill="#EF233C"
          font-family="{FONT}"
          font-size="11">

        SPIDER-VERSE / ACTIVE

    </text>

    <text x="875" y="427"
          text-anchor="end"
          fill="#94A3B8"
          font-family="{FONT}"
          font-size="11">

        MILES MORALES / ER

    </text>

</svg>
"""

# EJECUCIÓN PRINCIPAL #

def main():

    print("=" * 45)
    print("SPIDER-VERSE CONTRIBUTIONS")
    print("=" * 45)

    if not INPUT.exists():

        raise FileNotFoundError(
            "No se encontró github_stats.json"
        )

    print("Cargando contribuciones reales...")

    data = json.loads(
        INPUT.read_text(encoding="utf-8")
    )

    print("Generando animaciones de Miles Morales...")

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

    print("Spider-Verse generado correctamente.")
    print(f"Archivo: {OUTPUT}")


if __name__ == "__main__":

    main()


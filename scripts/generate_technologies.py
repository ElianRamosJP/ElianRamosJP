
# IMPORTACIONES #

import json
from copy import deepcopy
from pathlib import Path
import xml.etree.ElementTree as ET


# RUTAS Y CONFIGURACION SVG #

ROOT = Path(__file__).resolve().parents[1]
NS = "http://www.w3.org/2000/svg"

ET.register_namespace("", NS)


# CREAR ETIQUETAS SVG #

def tag(name):
    return f"{{{NS}}}{name}"


# AGREGAR ELEMENTOS AL  SVG #

def add(parent, kind, text=None, **attrs):
    node = ET.SubElement(parent, tag(kind), attrs)
    node.text = text
    return node


def main():

    # 1. LEER TECNOLOGIAS DEL JSON #

    data = json.loads(
        (ROOT / "data/technologies.json").read_text(
            encoding="utf-8"
        )
    )

    # 2. CARGAR LA PLANTILLA ORIGINAL DE TECNOLOGIAS Y HERRAMIENTAS #

    tree = ET.parse(
        ROOT / "assets/technologies-template.svg"
    )

    root = tree.getroot()
    body = root.find(tag("g"))
    groups = body.findall(tag("g"))

    templates = {}
    headings = {}

    # 3. RECUPERAR TARJETAS Y LOGOTIPOS  #
    for group in groups:

        key = group.find(tag("text")).text.split("./")[1]

        headings[key] = group.findall(tag("text"))[1].text

        for card in group.findall(tag("g")):

            name = card.findall(tag("text"))[-1].text
            templates[name] = card

        body.remove(group)

    # 4. GUARDAR TEMPORAL MENTE EL FOOTER #

    footer = list(body)[-3:]

    for node in footer:
        body.remove(node)

    # POSICION VERTICAL INICIAL 

    y = 120

    # 5. RECORRER LAS CATEGORIAS DEL JSON #

    for key, items in data.items():

        if not items:
            continue

        group = add(
            body,
            "g",
            transform=f"translate(25 {y})"
        )

        # COMANDO DE TERMINAL #

        add(
            group,
            "text",
            f"$ cd ./{key}",
            y="0",
            fill="#34D399",
            **{"font-size": "12"}
        )

        # TITULO DE CATEGORIA #

        add(
            group,
            "text",
            headings.get(key, key.upper()),
            x="850",
            y="0",
            fill="#94A3B8",
            **{
                "text-anchor": "end",
                "font-size": "10",
                "letter-spacing": "1"
            }
        )

        # 6. DISTRIBUIR MINIMO 4 TARJETAS POR FILA #

        for start in range(0, len(items), 4):

            row = items[start:start + 4]

            step = 850 / len(row)
            width = step - 10

            for i, item in enumerate(row):

                info = (
                    {"nombre": item}
                    if isinstance(item, str)
                    else item
                )

                name = info["nombre"]

                # 7. REUTILIZAR TARJETA EXISTENTE #

                if name in templates:

                    card = deepcopy(templates[name])
                    group.append(card)

                # 8. CREAR UNA TARJETA NUEVA #

                else:

                    color = info.get("color", "#60A5FA")

                    card = add(group, "g")

                    # FONDE Y BORDE #

                    rect = add(
                        card,
                        "rect",
                        height="58",
                        rx="7",
                        fill="#161B22",
                        stroke=color,
                        **{"stroke-opacity": ".55"}
                    )

                    # ANIMACION DEL BORDE #

                    add(
                        rect,
                        "animate",
                        attributeName="stroke-opacity",
                        values=".35;1;.35",
                        dur="3.5s",
                        repeatCount="indefinite"
                    )

                    # FONDO DEL ICONO #

                    add(
                        card,
                        "rect",
                        x="10",
                        y="10",
                        width="39",
                        height="38",
                        rx="6",
                        fill=color,
                        **{"fill-opacity": ".12"}
                    )

                    # ICONO DE LA TECNOLOGIA #

                    add(
                        card,
                        "text",
                        info.get(
                            "icono",
                            name[:2].upper()
                        ),
                        x="29.5",
                        y="34",
                        fill=color,
                        **{
                            "text-anchor": "middle",
                            "font-size": "12",
                            "font-weight": "bold"
                        }
                    )

                    # NOMBRE DE LA TECNOLOGIA #

                    add(
                        card,
                        "text",
                        name,
                        x="60",
                        y="34",
                        fill="#E2E8F0",
                        **{
                            "font-size": "15",
                            "font-weight": "bold"
                        }
                    )

                    # LINEA DECORATIVA INFERIOR #
                    add(
                        card,
                        "path",
                        stroke=color,
                        **{"stroke-opacity": ".8"}
                    )

                # 9. CALCULAR LA POSICION DE LA TARJETA #

                card.set(
                    "transform",
                    f"translate({i * step:.2f} "
                    f"{13 + start // 4 * 70})"
                )

                # AJUSTAR ANCHO #

                card.find(tag("rect")).set(
                    "width",
                    f"{width:.2f}"
                )

                # AJUSTAR LINEA INFERIOR #

                card.findall(tag("path"))[-1].set(
                    "d",
                    f"M10 57 H{width - 10:.2f}"
                )

                # AJUSTAR NOMBRES LARGOS #

                label = card.findall(tag("text"))[-1]

                if len(name) * 9 > width - 70:

                    label.set(
                        "textLength",
                        f"{width - 70:.2f}"
                    )

                    label.set(
                        "lengthAdjust",
                        "spacingAndGlyphs"
                    )

        # CALCULAR LA POSICION DE LA CATEGORIA #

        y += 91 + ((len(items) - 1) // 4) * 70

    # 10. AJUSTAR LA ALTURA TOTAL DEL SVJ #

    height = y + 45

    root.set("height", str(height))
    root.set("viewBox", f"0 0 900 {height}")

    root.find(tag("rect")).set(
        "height",
        str(height - 2)
    )

    # 11. RESTAURAR EL PIE DE PAGINA #

    for node in footer:

        attr = "cy" if node.tag == tag("circle") else "y"

        node.set(
            attr,
            str(height - (21 if attr == "cy" else 17))
        )

        body.append(node)

    # 12. ORGANIZAR Y GUARDAR EL SVJ #

    ET.indent(tree, space="    ")

    tree.write(
        ROOT / "assets/technologies.svg",
        encoding="utf-8",
        xml_declaration=True
    )

    print("SVG actualizado: assets/technologies.svg")


if __name__ == "__main__":
    main()


# IMPORTACIONES #

import os
import json
from pathlib import Path
from datetime import datetime, timedelta, timezone
from collections import defaultdict
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

# CONFIGURACIÓN

USERNAME = "ElianRamosJP"

TOKEN = os.getenv("ANALYTICS_TOKEN")

REST_URL = "https://api.github.com"
GRAPHQL_URL = "https://api.github.com/graphql"

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "data" / "github_stats.json"

# COLORES DE LOS LENGUAJES #

LANGUAGE_COLORS = {
    "Python": "#3776AB",
    "JavaScript": "#F7DF1E",
    "Java": "#F89820",
    "HTML": "#E34F26",
    "CSS": "#A78BFA",
    "Svelte": "#FF3E00",
    "TypeScript": "#3178C6",
    "SQL": "#336791",
    "PLpgSQL": "#336791",
    "Shell": "#89E051",
    "C++": "#00599C",
    "C": "#A8B9CC",
    "Otros": "#64748B"
}

# CONEXIÓN A GITHUB #

def github_request(url, payload=None):

    if not TOKEN:
        raise RuntimeError(
            "No se encontró ANALYTICS_TOKEN."
        )

    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "ElianRamosJP-Analytics",
        "X-GitHub-Api-Version": "2022-11-28"
    }

    data = None

    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    request = Request(
        url,
        data=data,
        headers=headers
    )

    try:

        with urlopen(request, timeout=60) as response:
            return json.loads(
                response.read().decode("utf-8")
            )

    except HTTPError as error:

        raise RuntimeError(
            f"Error de GitHub API: HTTP {error.code}"
        ) from error

    except URLError as error:

        raise RuntimeError(
            f"Error de conexión: {error.reason}"
        ) from error

# REPOSITORIOS PÚBLICOS #

def get_repositories():

    repositories = []
    page = 1

    while True:

        url = (
            f"{REST_URL}/users/{USERNAME}/repos"
            f"?type=owner&per_page=100&page={page}"
        )

        result = github_request(url)

        if not result:
            break

        repositories.extend(result)

        if len(result) < 100:
            break

        page += 1

    return [
        repo for repo in repositories
        if not repo["private"]
        and not repo["fork"]
    ]

# DISTRIBUCIÓN DE LENGUAJES #

def get_languages(repositories):

    languages = defaultdict(int)

    for repo in repositories:

        # EXCLUIR EL REPOSITORIO DEL PERFIL SUS SVG Y SCRIPTS NO DEBEN ALTERAR LAS ESTADISTICAS #
    
        if repo["name"].lower() == USERNAME.lower():
            continue

        print(f"Analizando: {repo['name']}")

        url = (
            f"{REST_URL}/repos/"
            f"{USERNAME}/{repo['name']}/languages"
        )

        result = github_request(url)

        for language, size in result.items():
            languages[language] += size

    total = sum(languages.values())

    if total == 0:
        return []

    ordered = sorted(
        languages.items(),
        key=lambda item: item[1],
        reverse=True
    )

    # MOSTRAR LOS 4 LENGUAJES PRINCIPALES #

    selected = ordered[:4]
    remaining = ordered[4:]

    if remaining:

        selected.append((
            "Otros",
            sum(size for _, size in remaining)
        ))

    distribution = []

    for language, size in selected:

        distribution.append({
            "nombre": language,
            "bytes": size,
            "porcentaje": round(
                size / total * 100, 2
            ),
            "color": LANGUAGE_COLORS.get(
                language,
                "#94A3B8"
            )
        })

    return distribution

# CONSULTA GRAPHQL #

def get_contributions():

    query = """
    query($username: String!) {

        user(login: $username) {

            login
            name

            contributionsCollection {

                totalCommitContributions
                totalPullRequestContributions
                totalIssueContributions
                totalPullRequestReviewContributions
                restrictedContributionsCount

                contributionCalendar {

                    totalContributions

                    weeks {

                        contributionDays {

                            date
                            weekday
                            contributionCount
                            color

                        }
                    }
                }
            }
        }
    }
    """

    payload = {
        "query": query,
        "variables": {
            "username": USERNAME
        }
    }

    result = github_request(
        GRAPHQL_URL,
        payload
    )

    if result.get("errors"):

        raise RuntimeError(
            "GraphQL: " +
            json.dumps(result["errors"])
        )

    user = result["data"]["user"]

    if user is None:
        raise RuntimeError("Usuario no encontrado.")

    return user["contributionsCollection"]

# PROCESAR CALENDARIO #

def process_calendar(calendar):

    days = []

    for week_index, week in enumerate(
        calendar["weeks"]
    ):

        for day in week["contributionDays"]:

            days.append({
                "fecha": day["date"],
                "semana": week_index,
                "dia": day["weekday"],
                "contribuciones": day[
                    "contributionCount"
                ],
                "color": day["color"]
            })

    return sorted(
        days,
        key=lambda day: day["fecha"]
    )

# CALCULAR RACHAS #

def calculate_streaks(days):

    longest = 0
    consecutive = 0
    previous = None

    for day in days:

        date = datetime.strptime(
            day["fecha"],
            "%Y-%m-%d"
        ).date()

        if day["contribuciones"] > 0:

            if previous == date - timedelta(days=1):
                consecutive += 1
            else:
                consecutive = 1

            longest = max(
                longest,
                consecutive
            )

        else:
            consecutive = 0

        previous = date

    current = 0

    reversed_days = list(reversed(days))

    # PERMITIR QUE EL ULTIMO DIA NO TENGA CONTRIBUCIONES #

    if (
        reversed_days
        and reversed_days[0]["contribuciones"] == 0
    ):
        reversed_days = reversed_days[1:]

    previous = None

    for day in reversed_days:

        date = datetime.strptime(
            day["fecha"],
            "%Y-%m-%d"
        ).date()

        if day["contribuciones"] == 0:
            break

        if (
            previous is not None
            and date != previous - timedelta(days=1)
        ):
            break

        current += 1
        previous = date

    return {
        "actual": current,
        "mas_larga": longest
    }

# ACTIVIDAD MENSUAL #

def calculate_monthly_activity(days):

    months = defaultdict(int)

    for day in days:

        month = day["fecha"][:7]

        months[month] += day["contribuciones"]

    return [
        {
            "mes": month,
            "contribuciones": total
        }
        for month, total in sorted(months.items())
    ]

# GENERAR ARCHIVO JSON #

def generate_stats():

    print("=" * 45)
    print("ULTIMATE GITHUB ANALYTICS")
    print("=" * 45)

    print("Consultando repositorios...")

    repositories = get_repositories()

    print("Consultando lenguajes...")

    languages = get_languages(repositories)

    print("Consultando contribuciones...")

    contributions = get_contributions()

    calendar = contributions[
        "contributionCalendar"
    ]

    days = process_calendar(calendar)

    streaks = calculate_streaks(days)

    monthly_activity = calculate_monthly_activity(
        days
    )

    stars = sum(
        repo["stargazers_count"]
        for repo in repositories
    )

    forks = sum(
        repo["forks_count"]
        for repo in repositories
    )

    stats = {

        "usuario": USERNAME,

        "actualizado": datetime.now(
            timezone.utc
        ).isoformat(),

        "periodo": {
            "inicio": days[0]["fecha"] if days else None,
            "fin": days[-1]["fecha"] if days else None
        },

        "estadisticas": {

            "repositorios": len(repositories),

            "estrellas": stars,

            "forks": forks,

            "commits": contributions[
                "totalCommitContributions"
            ],

            "pull_requests": contributions[
                "totalPullRequestContributions"
            ],

            "issues": contributions[
                "totalIssueContributions"
            ],

            "revisiones": contributions[
                "totalPullRequestReviewContributions"
            ],

            "contribuciones": calendar[
                "totalContributions"
            ]
        },

        "rachas": streaks,

        "lenguajes": languages,

        "actividad_mensual": monthly_activity,

        "calendario": days
    }

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # GUARDA PRIMERO UN ARCHIVO TEMPORAL PARA CONSERVAR EL JSON ANTERIOR EN CASO DE QUE ALGO FALLE 
    
    temporary = OUTPUT.with_suffix(".tmp")

    temporary.write_text(
        json.dumps(
            stats,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    temporary.replace(OUTPUT)

    print("\nEstadísticas generadas correctamente.")
    print(f"Archivo: {OUTPUT}")

    print(
        f"Repositorios: "
        f"{stats['estadisticas']['repositorios']}"
    )

    print(
        f"Contribuciones: "
        f"{stats['estadisticas']['contribuciones']}"
    )

    print(
        f"Racha actual: "
        f"{streaks['actual']} días"
    )

# EJECUCIÓN PRINCIPAL #

if __name__ == "__main__":

    generate_stats()

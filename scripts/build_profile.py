"""Atualiza as seções dinâmicas dos READMEs (inglês e português) e os SVGs. Usa só a biblioteca padrão.

Uso: GITHUB_TOKEN=... python scripts/build_profile.py\nBanners locais: python scripts/build_profile.py --banners-only
"""

import argparse
import json
import math
import os
import re
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path

USER = "Huarada"
ROOT = Path(__file__).resolve().parent.parent
BRT = timezone(timedelta(hours=-3))
PR_TYPES = ("feat", "fix", "test", "refactor", "docs")

# Projetos com registro de decisões técnicas.
PROJECTS = {
    "professor-VGC": "ADR.md",
    "FLAMSA": "docs/ADR.md",
    "vocal-stress-copilot": "ADR.md",
}

TEXT = {
    "en": {
        "readme": "README.md",
        "months": [
            "Jan",
            "Feb",
            "Mar",
            "Apr",
            "May",
            "Jun",
            "Jul",
            "Aug",
            "Sep",
            "Oct",
            "Nov",
            "Dec"
        ],
        "date": "{month} {d.day}, {d.year}",
        "point": ".",
        "merged_on": "merged on",
        "role": "Back-end engineering & AI integration",
        "banner_desc": "APIs, agents and cloud services. Built around validation and measurable results.",
        "total": "{} contributions in 12 months",
        "merged_total": "{} public PRs merged since the account was created",
        "weekly": "Contributions per week",
        "pr_focus": "What I ship",
        "pr_sample": "Sample of {} public merged PRs",
        "pr_labels": ["Features", "Fixes", "Tests", "Refactoring", "Docs"],
        "pr_other": "Other: {}% · Classified by title prefix",
        "pr_empty": "No merged PRs in this sample",
        "stats": "Public activity",
        "stats_note": "Activity counts, not a skill assessment",
        "stats_rows": [
            "Commits (12 months)",
            "PRs opened (all time)",
            "PRs merged (all time)",
            "Active repos (12 months)"
        ],
        "languages": "Project languages",
        "languages_note": "By code size, in 4 featured projects",
        "other": "Other",
        "result": "Evidence",
        "evidence_link": "Method and context",
        "source": "Code",
        "documentation": "Documentation",
        "demo": "Try the app",
        "projects": [
            {
                "name": "professor-VGC",
                "title": "ProfessorVGC · Evidence-based battle analysis",
                "summary": "Reconstructs Pokémon VGC replays, calculates damage and constrains hidden stat investment before an LLM explains the evidence.",
                "result": "Historical explanation benchmark: claim accuracy rose from **52% to 61% over 40 matches**. This evaluates archived explanations, not current spread inference.",
                "stack": "Python · FastAPI · Node.js · Google ADK · Cloud Run",
                "evidence": "docs/validation-evidence.md",
                "documentation": "docs/bo3-inference/README.md",
                "demo": "https://professorvgc-343221942380.us-central1.run.app/"
            },
            {
                "name": "FLAMSA",
                "title": "FLAMSA · Scientific data and source-grounded answers",
                "summary": "Explores NASA combustion investigations with deterministic ranking, document retrieval and citation validation. Built for NASA Space Apps 2026.",
                "result": "**1,615 curated records from 15 investigations**, plus 2,390 searchable passages from 20 scientific documents.",
                "stack": "Python · LangChain · LangGraph · RAG · Data validation",
                "evidence": "README.md#4-nasa-data-and-how-we-use-it",
                "documentation": "docs/specs/ai-orchestration-contracts.md",
                "demo": "https://www.flamsa.earth"
            },
            {
                "name": "vocal-stress-copilot",
                "title": "Vocal Stress Co-Pilot · Real-time voice agents",
                "summary": "Connects transcription, acoustic signals and two agents: the interviewer cannot access scores; a separate analyst explains evidence to a human reviewer.",
                "result": "**Two agents with separate access to evidence**, implemented for the AssemblyAI hackathon. Voice signals describe arousal, not whether someone is telling the truth.",
                "stack": "Python · AssemblyAI · WebSockets · Tool calling",
                "evidence": "ADR.md#adr-002",
                "documentation": "ARCHITECTURE.md"
            },
            {
                "name": "finstatement",
                "title": "FinStatement · Financial reports into structured data",
                "summary": "Extracts financial statements from text-based PDFs, calculates metrics and exports spreadsheets, with optional LLM analysis grounded in the extracted numbers.",
                "result": "The documented flow extracts data in **about 2 seconds**, with optional AI analysis adding **20–30 seconds**.",
                "stack": "Python · PDF extraction · REST APIs · LLM integration",
                "evidence": "README.md#como-usar",
                "documentation": "README.md"
            }
        ]
    },
    "pt": {
        "readme": "README.pt-BR.md",
        "months": [
            "jan",
            "fev",
            "mar",
            "abr",
            "mai",
            "jun",
            "jul",
            "ago",
            "set",
            "out",
            "nov",
            "dez"
        ],
        "date": "{d.day:02}/{d.month:02}/{d.year}",
        "point": ",",
        "merged_on": "mesclada em",
        "role": "Engenharia back-end e integração de IA",
        "banner_desc": "APIs, agentes e serviços em nuvem. Com validação e resultados mensuráveis.",
        "total": "{} contribuições em 12 meses",
        "merged_total": "{} PRs públicas mescladas desde o início da conta",
        "weekly": "Contribuições por semana",
        "pr_focus": "O que entrego nas PRs",
        "pr_sample": "Amostra de {} PRs públicas mescladas",
        "pr_labels": ["Features", "Correções", "Testes", "Refatoração", "Docs"],
        "pr_other": "Outros: {}% · Classificação pelo título",
        "pr_empty": "Nenhuma PR mesclada nesta amostra",
        "stats": "Atividade pública",
        "stats_note": "Contagens de atividade, sem nota de habilidade",
        "stats_rows": [
            "Commits (12 meses)",
            "PRs criadas (total)",
            "PRs mescladas (total)",
            "Repos ativos (12 meses)"
        ],
        "languages": "Linguagens dos projetos",
        "languages_note": "Por tamanho do código, em 4 projetos",
        "other": "Outras",
        "result": "Evidência",
        "evidence_link": "Método e contexto",
        "source": "Código",
        "documentation": "Documentação",
        "demo": "Experimentar",
        "projects": [
            {
                "name": "professor-VGC",
                "title": "ProfessorVGC · Análise de partidas com evidências",
                "summary": "Reconstrói replays de Pokémon VGC, calcula dano e restringe o investimento oculto em atributos antes de um LLM explicar as evidências.",
                "result": "Avaliação histórica de explicações: acurácia de **52% para 61% em 40 partidas**. O teste avalia as explicações arquivadas, não a inferência atual de atributos.",
                "stack": "Python · FastAPI · Node.js · Google ADK · Cloud Run",
                "evidence": "docs/validation-evidence.md",
                "documentation": "docs/bo3-inference/README.md",
                "demo": "https://professorvgc-343221942380.us-central1.run.app/"
            },
            {
                "name": "FLAMSA",
                "title": "FLAMSA · Dados científicos e respostas com fontes",
                "summary": "Explora investigações de combustão da NASA com ranking determinístico, busca em documentos e validação de citações. Feito para o NASA Space Apps 2026.",
                "result": "**1.615 registros curados de 15 investigações**, além de 2.390 trechos pesquisáveis de 20 documentos científicos.",
                "stack": "Python · LangChain · LangGraph · RAG · Validação de dados",
                "evidence": "README.md#4-nasa-data-and-how-we-use-it",
                "documentation": "docs/specs/ai-orchestration-contracts.md",
                "demo": "https://www.flamsa.earth"
            },
            {
                "name": "vocal-stress-copilot",
                "title": "Vocal Stress Co-Pilot · Agentes de voz em tempo real",
                "summary": "Conecta transcrição, sinais acústicos e dois agentes: o entrevistador não acessa as pontuações; um analista separado explica as evidências para revisão humana.",
                "result": "**Dois agentes com acesso separado às evidências**, implementados para o hackathon da AssemblyAI. Os sinais de voz descrevem ativação emocional, não a veracidade da fala.",
                "stack": "Python · AssemblyAI · WebSockets · Tool calling",
                "evidence": "ADR.md#adr-002",
                "documentation": "ARCHITECTURE.md"
            },
            {
                "name": "finstatement",
                "title": "FinStatement · De relatórios a dados estruturados",
                "summary": "Extrai demonstrações financeiras de PDFs com texto, calcula indicadores e exporta planilhas, com análise opcional por LLM baseada nos números extraídos.",
                "result": "O fluxo documentado extrai dados em **cerca de 2 segundos**, com **20–30 segundos adicionais** para a análise opcional de IA.",
                "stack": "Python · Extração de PDFs · APIs REST · Integração de LLMs",
                "evidence": "README.md#como-usar",
                "documentation": "README.md"
            }
        ]
    }
}

# is:public nas buscas e isPrivate nos repositórios: um token pessoal não pode vazar dados privados.
QUERY = """
query($login: String!, $merged: String!, $opened: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
      commits: commitContributionsByRepository(maxRepositories: 100) { ...count }
    }
    prs: contributionsCollection {
      byRepo: pullRequestContributionsByRepository(maxRepositories: 100) {
        repository { name isPrivate }
        contributions { totalCount }
      }
    }
  }
  merged: search(query: $merged, type: ISSUE, first: 100) {
    issueCount
    nodes { ... on PullRequest { title url mergedAt repository { nameWithOwner } } }
  }
  opened: search(query: $opened, type: ISSUE) { issueCount }
}
fragment count on CommitContributionsByRepository {
  repository { name isPrivate }
  contributions { totalCount }
}
"""

THEMES = {
    "dark": {
        "bg": "#12333a", "ink": "#eef5f3", "muted": "#a9c2c1", "line": "#2b5159",
        "code": "#1aa3bd", "model": "#c98f2e", "on": "#08191d",
    },
    "light": {
        "bg": "#e6eeee", "ink": "#12333a", "muted": "#4a676b", "line": "#c3d3d4",
        "code": "#00809c", "model": "#a86400", "on": "#ffffff",
    },
}  # fmt: skip

SANS = "font-family=\"-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""
# Banners editáveis: https://www.figma.com/design/fNTg8CP0mbK506Impq0FOV


def fetch(url, token=None, body=None):
    headers = {"User-Agent": "profile-readme"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def fetch_github(token):
    variables = {
        "login": USER,
        "merged": f"author:{USER} is:pr is:merged is:public sort:created-desc",
        "opened": f"author:{USER} is:pr is:public",
    }
    body = json.dumps({"query": QUERY, "variables": variables}).encode()
    result = json.loads(fetch("https://api.github.com/graphql", token, body))
    if result.get("errors"):
        raise RuntimeError(f"GraphQL: {result['errors']}")
    return result["data"]


def md(text):
    """Escapa texto externo (títulos de PRs e ADRs) para uso em Markdown."""
    return re.sub(r"([\\`*_\[\]|~])", r"\\\1", escape(text, quote=False))


def slug(heading):
    """Âncora que o GitHub gera para um título."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def latest_adr(text):
    """(número, título, âncora) do ADR de maior número; a ordem no arquivo nem sempre é a numérica."""
    found = re.findall(r"^#{2,3} (ADR-(\d+)\s+[-—–]\s+(.+?))\s*$", text, re.M)
    if not found:
        raise ValueError("nenhum ADR encontrado")
    heading, number, title = max(found, key=lambda item: int(item[1]))
    return number, title, slug(heading)


def day(iso, t):
    d = datetime.fromisoformat(iso).astimezone(BRT)
    return t["date"].format(d=d, month=t["months"][d.month - 1])


def replace_section(readme, name, content):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if readme.count(start) != 1 or readme.count(end) != 1:
        raise ValueError(f"marcadores de '{name}' ausentes ou repetidos no README")
    before, rest = readme.split(start)
    _, after = rest.split(end)
    return f"{before}{start}\n{content}\n{end}{after}"


def project_blocks(t):
    """Projetos editoriais: o cron preserva descrições e links de evidência."""
    blocks = []
    for project in t["projects"]:
        url = f"https://github.com/{USER}/{project['name']}"
        links = [f"[{t['source']}]({url})",
                 f"[{t['documentation']}]({url}/blob/HEAD/{project['documentation']})"]
        if project.get("demo"):
            links.append(f"[{t['demo']}]({project['demo']})")
        blocks.append(
            f"### {project['title']}\n\n{project['summary']}\n\n"
            f"**{t['result']}:** {project['result']} "
            f"[{t['evidence_link']}]({url}/blob/HEAD/{project['evidence']})\n\n"
            f"<sub>{project['stack']}</sub>\n\n" + " · ".join(links)
        )
    return "\n\n".join(blocks)


def merged_list(prs, t):
    return "\n".join(
        f"- [{md(pr['title'])}]({pr['url']})<br>"
        f"<sub>{pr['repository']['nameWithOwner']}, {t['merged_on']} {day(pr['mergedAt'], t)}</sub>"
        for pr in prs
    )


def notes_list(adrs):
    return "\n".join(
        f"- **{repo}**, ADR {number}: "
        f"[{md(title)}](https://github.com/{USER}/{repo}/blob/HEAD/{path}#{anchor})"
        for repo, path, (number, title, anchor) in adrs
    )


def medium_list(feed):
    lines = []
    for item in ET.fromstring(feed).iter("item"):
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").split("?")[0]
        if title and re.fullmatch(r"https://([\w-]+\.)?medium\.com/[^\s()<>]+", link):
            lines.append(f"- [{md(title)}]({link})")
    if not lines:
        raise ValueError("feed do Medium sem artigos")
    return "\n".join(lines[:5])


def hero_svg(c, t, mobile=False):
    """Vetores exportados do Figma; texto em curvas mantém a fonte no GitHub."""
    lang = "en" if t["readme"] == "README.md" else "pt"
    variant = "-mobile" if mobile else ""
    svg = (ROOT / f"scripts/banners/hero-{lang}{variant}.svg").read_text(encoding="utf-8")
    for original, token in {
        "#E6EEEE": "bg", "#12333A": "ink", "#4A676B": "muted",
        "#00809C": "code", "#C3D3D4": "line",
    }.items():
        svg = svg.replace(original, c[token])
    svg = svg.replace(
        "<svg ", '<svg role="img" aria-labelledby="hero-title hero-desc" ', 1
    )
    title = escape(f"Lucas Harada — {t['role']}")
    description = escape(t["banner_desc"])
    return svg.replace(">", f'><title id="hero-title">{title}</title>'
                       f'<desc id="hero-desc">{description}</desc>', 1).rstrip() + "\n"


def card(c, width, height, title, note, body):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="t">
<title id="t">{title}</title>
<rect width="{width}" height="{height}" rx="10" fill="{c['bg']}"/>
<g {SANS} font-size="17" fill="{c['ink']}">
<text x="24" y="46" font-size="26" font-weight="600">{title}</text>
<text x="24" y="76" font-size="18" fill="{c['muted']}">{note}</text>
{body}
</g>
</svg>
"""


def percent(part, whole):
    return 100 * part / whole if whole else 0


def stats_svg(c, t, values):
    rows = "".join(
        f'<text x="24" y="{122 + i * 36}">{label}</text>'
        f'<text x="416" y="{122 + i * 36}" text-anchor="end" font-weight="600">{value}</text>'
        for i, (label, value) in enumerate(zip(t["stats_rows"], values, strict=True))
    )
    return card(c, 440, 264, t["stats"], t["stats_note"], rows)


def pr_types(titles):
    """Categorias reconhecidas; prefixos restantes entram em Outros."""
    found = Counter(
        match[1].lower()
        for title in titles
        if (match := re.match(r"(\w+)(?:\([^)]*\))?!?:", title))
    )
    return [found[kind] for kind in PR_TYPES]


def pr_focus_svg(c, t, titles):
    counts = pr_types(titles)
    shares = [percent(count, len(titles)) for count in counts]
    scale = max(25, math.ceil(max(shares, default=0) / 25) * 25)
    cx, cy, radius = 220, 250, 112

    def point(i, distance):
        angle = math.radians(-90 + i * 360 / len(PR_TYPES))
        return cx + distance * math.cos(angle), cy + distance * math.sin(angle)

    def polygon(distances, style):
        points = " ".join("{:.1f},{:.1f}".format(*point(i, r)) for i, r in enumerate(distances))
        return f'<polygon points="{points}" {style}/>'

    parts = []
    for fraction in (0.25, 0.5, 0.75, 1):
        parts.append(polygon(
            [radius * fraction] * len(PR_TYPES),
            f'fill="none" stroke="{c["line"]}" stroke-width="1"',
        ))
    for i in range(len(PR_TYPES)):
        x, y = point(i, radius)
        parts.append(f'<path d="M{cx} {cy}L{x:.1f} {y:.1f}" stroke="{c["line"]}"/>')
    for fraction in (0.5, 1):
        parts.append(
            f'<text x="{cx + 7}" y="{cy - radius * fraction + 5}" '
            f'font-size="12" fill="{c["muted"]}">{scale * fraction:g}%</text>'
        )
    if titles:
        parts.append(polygon(
            [radius * share / scale for share in shares],
            f'fill="{c["code"]}" fill-opacity=".22" stroke="{c["code"]}" stroke-width="2.5"',
        ))
        for i, share in enumerate(shares):
            x, y = point(i, radius * share / scale)
            parts.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{c["code"]}" '
                f'stroke="{c["bg"]}" stroke-width="2"/>'
            )
    else:
        parts.append(
            f'<text x="{cx}" y="{cy + 8}" text-anchor="middle" font-size="15">'
            f'{t["pr_empty"]}</text>'
        )
    positions = [(220, 105), (365, 201), (320, 380), (120, 380), (75, 201)]
    for label, share, (x, y) in zip(t["pr_labels"], shares, positions, strict=True):
        parts.append(
            f'<text x="{x}" y="{y}" text-anchor="middle" font-size="17">{label}'
            f'<tspan x="{x}" dy="23" font-weight="600">{share:.0f}%</tspan></text>'
        )
    other = percent(len(titles) - sum(counts), len(titles))
    parts.append(
        f'<text x="{cx}" y="446" text-anchor="middle" font-size="14" fill="{c["muted"]}">'
        f'{t["pr_other"].format(round(other))}</text>'
    )
    svg = card(c, 440, 472, t["pr_focus"], t["pr_sample"].format(len(titles)), "".join(parts))
    description = "; ".join(
        f"{label}: {count} ({share:.1f}%)"
        for label, count, share in zip(t["pr_labels"], counts, shares, strict=True)
    )
    description += f"; {t['pr_other'].format(round(other))}"
    return svg.replace('aria-labelledby="t"', 'aria-labelledby="t d"').replace(
        "</title>", f'</title><desc id="d">{escape(description)}</desc>', 1
    )


def activity_svg(c, t, weeks, total, merged):
    """weeks: lista de (data do primeiro dia, contribuições na semana)."""
    left, base, height, step = 62, 296, 150, 15
    top = max(10, -(-max(count for _, count in weeks) // 10) * 10)
    marks, previous = [], None
    for i, (first_day, count) in enumerate(weeks):
        x = left + i * step
        if count:
            h = max(2, count / top * height)
            r = min(4, h)
            marks.append(
                f'<path d="M{x} {base}v{-(h - r):.1f}q0 {-r:.1f} {r:.1f} {-r:.1f}h{11 - 2 * r:.1f}'
                f'q{r:.1f} 0 {r:.1f} {r:.1f}v{h - r:.1f}z" fill="{c["code"]}"/>'
            )
        month = date.fromisoformat(first_day).month
        # Rótulo a cada dois meses, sem colar na borda direita.
        if previous and month != previous and month % 2 and i < len(weeks) - 2:
            marks.append(f'<text x="{x}" y="{base + 26}">{t["months"][month - 1]}</text>')
        previous = month
    grid = "".join(
        f'<line x1="{left}" x2="856" y1="{base - f * height}" y2="{base - f * height}" '
        f'stroke="{c["line"]}"/>'
        f'<text x="{left - 10}" y="{base - f * height + 6}" text-anchor="end">{int(top * f)}</text>'
        for f in (0, 0.5, 1)
    )
    body = (
        f'<g fill="{c["muted"]}"><text x="24" y="122">{t["weekly"]}</text>{grid}{"".join(marks)}</g>'
    )
    return card(c, 880, 346, t["total"].format(total), t["merged_total"].format(merged), body)


def public_counts(entries):
    return Counter({
        entry["repository"]["name"]: entry["contributions"]["totalCount"]
        for entry in entries
        if not entry["repository"]["isPrivate"]
    })  # fmt: skip


def main():
    data = fetch_github(os.environ["GITHUB_TOKEN"])
    user, merged, opened = data["user"], data["merged"], data["opened"]["issueCount"]
    adrs = [
        (repo, path, latest_adr(fetch(f"https://raw.githubusercontent.com/{USER}/{repo}/HEAD/{path}")))
        for repo, path in PROJECTS.items()
        if path
    ]
    contributions = user["contributionsCollection"]
    calendar = contributions["contributionCalendar"]
    weeks = [
        (week["contributionDays"][0]["date"], sum(d["contributionCount"] for d in week["contributionDays"]))
        for week in calendar["weeks"]
    ]
    commits = public_counts(contributions["commits"])
    prs = public_counts(user["prs"]["byRepo"])
    by_repo = (commits + prs).most_common()
    total, count = calendar["totalContributions"], merged["issueCount"]
    stats = [commits.total(), opened, count, len(by_repo)]

    # O Medium às vezes bloqueia servidores: nesse caso, a lista atual fica como está.
    try:
        articles = medium_list(fetch("https://medium.com/feed/@lucasharada51"))
    except (OSError, ET.ParseError, ValueError) as error:
        articles = None
        print(f"::warning::Artigos do Medium não atualizados: {error}")

    # Monta tudo antes de gravar: se algo falhar, a página atual continua intacta.
    outputs = banner_outputs()
    for lang, t in TEXT.items():
        readme_path = ROOT / t["readme"]
        readme = readme_path.read_text(encoding="utf-8")
        sections = {
            "repos": project_blocks(t),
            "prs": merged_list(merged["nodes"][:3], t),
            "notas": notes_list(adrs),
        }
        if articles:
            sections["artigos"] = articles
        for name, content in sections.items():
            readme = replace_section(readme, name, content)
        outputs[readme_path] = readme
        for theme, c in THEMES.items():
            cards = {
                "stats": stats_svg(c, t, stats),
                "activity": activity_svg(c, t, weeks, total, count),
                "pr-focus": pr_focus_svg(c, t, [pr["title"] for pr in merged["nodes"]]),
            }
            for name, svg in cards.items():
                outputs[ROOT / f"assets/{name}-{lang}-{theme}.svg"] = svg

    write_outputs(outputs)


def banner_outputs():
    return {
        ROOT / f"assets/hero-{lang}{'-mobile' if mobile else ''}-{theme}.svg": hero_svg(c, t, mobile)
        for lang, t in TEXT.items()
        for theme, c in THEMES.items()
        for mobile in (False, True)
    }


def write_outputs(outputs):
    (ROOT / "assets").mkdir(exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--banners-only", action="store_true",
                        help="Regenerate banners locally without API access or a token.")
    args = parser.parse_args()
    if args.banners_only:
        write_outputs(banner_outputs())
    else:
        main()

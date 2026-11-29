"""Atualiza as seções dinâmicas dos READMEs (inglês e português) e os SVGs. Usa só a biblioteca padrão.

Uso: GITHUB_TOKEN=... python scripts/build_profile.py
"""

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

# repositório -> (workflow de CI, arquivo de ADRs). Os marcos ficam em TEXT, na mesma ordem.
PROJECTS = {
    "professor-VGC": ("ci.yml", "ADR.md"),
    "FLAMSA": (None, "docs/ADR.md"),
    "vocal-stress-copilot": ("tests.yml", "ADR.md"),
    "finstatement": (None, None),
}

# Banner: (skills da área, skills de outras áreas usadas junto nos projetos). Nomes e frases em TEXT.
AREAS = [
    (
        ["Google ADK", "LangChain", "LangGraph", "RAG", "Tool calling", "OpenAI, Gemini", "Voice agents"],
        ["Python", "FastAPI", "Pydantic", "WebSockets", "Cloud Run"],
    ),
    (
        ["Python", "Java", "FastAPI", "Node.js", "SQL", "Pydantic", "Clean Architecture"],
        ["REST APIs", "WebSockets", "pytest", "Docker", "Firestore"],
    ),
    (
        ["Cloud Run", "Cloud Tasks", "Firestore", "AWS", "Docker", "GitHub Actions", "pytest"],
        ["Python", "FastAPI", "Node.js"],
    ),
    (
        ["Salesforce", "Apex", "SOQL", "SAP API", "WhatsApp", "REST APIs", "WebSockets"],
        ["Cloud Run"],
    ),
]

# Eixos do radar: prefixos de Conventional Commits nos títulos das PRs.
PR_TYPES = ["feat", "fix", "test", "refactor", "docs"]

TEXT = {
    "en": {
        "readme": "README.md",
        "months": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
        "date": "{month} {d.day}, {d.year}",
        "point": ".",
        "milestones": [
            "No range excluded the true value: 7,920 of 7,920 in simulated series",
            "1,615 curated records from 15 NASA investigations",
            "Voice agent submitted to the AssemblyAI hackathon",
            "From 3 hours to 30 seconds per investor relations report",
        ],
        "table": "| Project | Milestone | Stars | Merged PRs | Last push | CI |",
        "no_ci": "No CI",
        "merged_on": "merged on",
        "role": "Back-end engineer and AI integration",
        "improving": "Always improving at building AI into products and systems",
        "rest": "From the API to the language model, in complete products",
        "areas": [
            ("Generative AI", "Agents and LLMs that answer from validated data"),
            ("Back-end", "APIs and services with clear architecture and automated tests"),
            ("Cloud, delivery", "Containerized services with queues and continuous integration"),
            ("Integrations", "CRM, invoices and messaging connected by back-end services"),
        ],
        "own": "Skills in this area",
        "shared": "Skills from other areas, used together",
        "total": "{} contributions in 12 months",
        "merged_total": "{} public PRs merged since the account was created",
        "weekly": "Contributions per week",
        "stats": "GitHub stats",
        "stats_note": "Public data. Grade: GitHub Readme Stats",
        "stats_rows": ["Stars", "Commits (12 months)", "PRs opened", "PRs merged", "Active repos (12 months)"],
        "grade": "Grade",
        "languages": "Most used languages",
        "languages_note": "By code size, in 4 featured projects",
        "other": "Other",
        "overview": "Activity overview",
        "overview_note": "Public activity. Left: last 12 months. Right: latest merged PRs.",
        "by_repo": "Commits and PRs by repository",
        "more_repos": "Other repositories: {}",
        "metrics": ["Active days", "Longest streak", "Commits / PRs"],
        "days": "{} days",
        "by_type": "Type of the latest {} merged PRs",
        "types": ["Features", "Fixes", "Tests", "Refactoring", "Docs"],
        "other_types": "Other types: {}%",
    },
    "pt": {
        "readme": "README.pt-BR.md",
        "months": "jan fev mar abr mai jun jul ago set out nov dez".split(),
        "date": "{d.day:02}/{d.month:02}/{d.year}",
        "point": ",",
        "milestones": [
            "Nenhum intervalo excluiu o valor real: 7.920 de 7.920 em séries simuladas",
            "1.615 registros curados de 15 investigações da NASA",
            "Agente de voz entregue no hackathon da AssemblyAI",
            "De 3 horas para 30 segundos por relatório de RI",
        ],
        "table": "| Projeto | Marco | Estrelas | PRs mescladas | Último push | CI |",
        "no_ci": "Sem CI",
        "merged_on": "mesclada em",
        "role": "Engenheiro back-end e integração de IA",
        "improving": "Em constante aperfeiçoamento em IA integrada a produtos e sistemas",
        "rest": "Da API ao modelo de linguagem, em produtos completos",
        "areas": [
            ("IA generativa", "Agentes e LLMs que respondem com base em dados validados"),
            ("Back-end", "APIs e serviços com arquitetura clara e testes automatizados"),
            ("Nuvem e entrega", "Serviços em contêineres, com filas e integração contínua"),
            ("Integrações", "CRM, faturas e mensagens conectados por serviços de back-end"),
        ],
        "own": "Skills da área",
        "shared": "Skills de outras áreas, usadas em conjunto",
        "total": "{} contribuições em 12 meses",
        "merged_total": "{} PRs públicas mescladas desde o início da conta",
        "weekly": "Contribuições por semana",
        "stats": "Estatísticas do GitHub",
        "stats_note": "Dados públicos. Nota: GitHub Readme Stats",
        "stats_rows": ["Estrelas", "Commits (12 meses)", "PRs criadas", "PRs mescladas", "Repos ativos (12 meses)"],
        "grade": "Nota",
        "languages": "Linguagens mais usadas",
        "languages_note": "Por tamanho do código, em 4 projetos",
        "other": "Outras",
        "overview": "Visão geral da atividade",
        "overview_note": "Atividade pública. À esquerda: 12 meses. À direita: últimas PRs mescladas.",
        "by_repo": "Commits e PRs por repositório",
        "more_repos": "Outros repositórios: {}",
        "metrics": ["Dias ativos", "Maior sequência", "Commits / PRs"],
        "days": "{} dias",
        "by_type": "Tipo das últimas {} PRs mescladas",
        "types": ["Recursos", "Correções", "Testes", "Refatoração", "Docs"],
        "other_types": "Outros tipos: {}%",
    },
}

# is:public nas buscas e isPrivate nos repositórios: um token pessoal não pode vazar dados privados.
QUERY = """
query($login: String!, $merged: String!, $opened: String!, $issues: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
      commits: commitContributionsByRepository(maxRepositories: 100) { ...count }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      nodes {
        name stargazerCount pushedAt
        pullRequests(states: MERGED) { totalCount }
        languages(first: 20) { edges { size node { name } } }
      }
    }
    prs: contributionsCollection {
      byRepo: pullRequestContributionsByRepository(maxRepositories: 100) {
        repository { name isPrivate }
        contributions { totalCount }
      }
      reviews: pullRequestReviewContributionsByRepository(maxRepositories: 100) {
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
  issues: search(query: $issues, type: ISSUE) { issueCount }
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
# "Lucas Harada" em Barlow Semi Condensed SemiBold (licença OFL), convertido em curvas.
NAME = (Path(__file__).parent / "name-outline.txt").read_text(encoding="utf-8")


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
        "issues": f"author:{USER} is:issue is:public",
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


def repos_table(repos, t):
    rows = [t["table"], "|---|---|--:|--:|---|---|"]
    for (name, (workflow, _)), milestone in zip(PROJECTS.items(), t["milestones"], strict=True):
        repo, url = repos[name], f"https://github.com/{USER}/{name}"
        ci = t["no_ci"]
        if workflow:
            run = f"{url}/actions/workflows/{workflow}"
            ci = f"[![CI: {name}]({run}/badge.svg)]({run})"
        rows.append(
            f"| [{name}]({url}) | {milestone} | {repo['stargazerCount']} "
            f"| {repo['pullRequests']['totalCount']} | {day(repo['pushedAt'], t)} | {ci} |"
        )
    return "\n".join(rows)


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


def hero_svg(c, t):
    def x(column):
        return 24 + column * 211

    cells = {
        skill: (x(column), 318 + row * 38)
        for column, (skills, _) in enumerate(AREAS)
        for row, skill in enumerate(skills)
    }

    def label(skill, fill):
        left, top = cells[skill]
        return f'<text x="{left + 10}" y="{top + 23}" fill="{fill}">{skill}</text>'

    def lit(skill, color):
        left, top = cells[skill]
        return (
            f'<rect x="{left}" y="{top}" width="199" height="32" rx="4" fill="{color}"/>'
            + label(skill, c["on"])
        )

    heads, layers, phrases = [], [], []
    for i, ((name, phrase), (own, shared)) in enumerate(zip(t["areas"], AREAS, strict=True)):
        # Atraso negativo: as quatro áreas já começam defasadas, sem espera.
        delay = f'style="animation-delay:{i * 4 - 16}s"'
        heads.append(f'<text x="{x(i) + 10}" y="294">{name}</text>')
        layers.append(
            f'<g class="area" {delay}>'
            f'<rect x="{x(i)}" y="304" width="199" height="4" fill="{c["code"]}"/>'
            + "".join(lit(skill, c["code"]) for skill in own)
            + "".join(lit(skill, c["model"]) for skill in shared)
            + "</g>"
        )
        phrases.append(f'<text class="phrase" {delay} x="24" y="248">{phrase}</text>')
    skills = "".join(label(skill, c["ink"]) for skill in cells)
    summary = "; ".join(f"{name}: {', '.join(own)}" for (name, _), (own, _) in zip(t["areas"], AREAS))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 640" role="img" aria-labelledby="t d">
<title id="t">Lucas Harada. {t['role']}</title>
<desc id="d">{summary}.</desc>
<style>
.area, .phrase, .legend {{ opacity: 0; }}
@media (prefers-reduced-motion: no-preference) {{
  .area {{ animation: area 16s linear infinite; }}
  .phrase {{ animation: phrase 16s linear infinite; }}
  .rest {{ opacity: 0; }}
  .legend {{ opacity: 1; }}
}}
@keyframes area {{ 0% {{ opacity: 0; }} 2.5%, 25% {{ opacity: 1; }} 27.5%, 100% {{ opacity: 0; }} }}
@keyframes phrase {{ 0%, 2% {{ opacity: 0; }} 4%, 23% {{ opacity: 1; }} 25%, 100% {{ opacity: 0; }} }}
</style>
<rect width="880" height="640" rx="10" fill="{c['bg']}"/>
<path transform="translate(17 104) scale(1.1)" d="{NAME}" fill="{c['ink']}"/>
<g {SANS} fill="{c['ink']}">
<text x="24" y="152" font-size="28" font-weight="600">{t['role']}</text>
<text x="24" y="187" font-size="22" fill="{c['muted']}">{t['improving']}</text>
<path d="M24 212H856" stroke="{c['line']}" stroke-width="2"/>
<g font-size="22">
<text class="rest" x="24" y="248">{t['rest']}</text>
{''.join(phrases)}
</g>
<g font-size="22" font-weight="600">{''.join(heads)}</g>
<g font-size="21">{skills}{''.join(layers)}</g>
<g class="legend" font-size="18" fill="{c['muted']}">
<rect x="24" y="602" width="18" height="18" rx="3" fill="{c['code']}"/><text x="52" y="617">{t['own']}</text>
<rect x="235" y="602" width="18" height="18" rx="3" fill="{c['model']}"/><text x="263" y="617">{t['shared']}</text>
</g>
</g>
</svg>
"""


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


def grade(commits, prs, issues, reviews, stars, followers):
    """(nota, percentil) pela fórmula do GitHub Readme Stats (MIT); percentil menor é melhor.

    https://github.com/anuraghazra/github-readme-stats/blob/master/src/calculateRank.js
    """

    def exponential(x):
        return 1 - 2**-x

    def log_normal(x):
        return x / (1 + x)

    score = (
        2 * exponential(commits / 250)
        + 3 * exponential(prs / 50)
        + exponential(issues / 25)
        + exponential(reviews / 2)
        + 4 * log_normal(stars / 50)
        + log_normal(followers / 10)
    )
    percentile = (1 - score / 12) * 100
    limits = [1, 12.5, 25, 37.5, 50, 62.5, 75, 87.5, 100]
    levels = ["S", "A+", "A", "A-", "B+", "B", "B-", "C+", "C"]
    return next(level for limit, level in zip(limits, levels) if percentile <= limit), percentile


def stats_svg(c, t, values, level, percentile):
    rows = "".join(
        f'<text x="24" y="{122 + i * 36}">{label}</text>'
        f'<text x="276" y="{122 + i * 36}" text-anchor="end" font-weight="600">{value}</text>'
        for i, (label, value) in enumerate(zip(t["stats_rows"], values, strict=True))
    )
    ring = 'cx="360" cy="176" r="50" fill="none" stroke-width="10"'
    body = (
        f'{rows}<circle {ring} stroke="{c["line"]}"/>'
        f'<circle {ring} stroke="{c["code"]}" pathLength="100" stroke-dasharray="{100 - percentile:.1f} 100" '
        f'transform="rotate(-90 360 176)"/>'
        f'<text x="360" y="188" text-anchor="middle" font-size="34" font-weight="700">{level}</text>'
        f'<text x="360" y="258" text-anchor="middle" fill="{c["muted"]}">{t["grade"]}</text>'
    )
    return card(c, 440, 300, t["stats"], t["stats_note"], body)


def language_shares(repos):
    """As cinco maiores linguagens e o restante (chave None), em % dos bytes dos projetos em destaque."""
    sizes = Counter()
    for name in PROJECTS:
        for edge in repos[name]["languages"]["edges"]:
            sizes[edge["node"]["name"]] += edge["size"]
    total, top = sum(sizes.values()), sizes.most_common(5)
    shares = [(name, percent(size, total)) for name, size in top]
    if len(sizes) > 5:
        shares.append((None, percent(total - sum(size for _, size in top), total)))
    return shares


def languages_svg(c, t, shares):
    body = "".join(
        f'<text x="24" y="{116 + i * 32}">{escape(name or t["other"])}</text>'
        f'<rect x="136" y="{104 + i * 32}" width="{max(2, share * 2):.1f}" height="14" rx="3" fill="{c["code"]}"/>'
        f'<text x="416" y="{116 + i * 32}" text-anchor="end">{f"{share:.1f}%".replace(".", t["point"])}</text>'
        for i, (name, share) in enumerate(shares)
    )
    return card(c, 440, 300, t["languages"], t["languages_note"], body)


def streaks(counts):
    """(dias com contribuição, maior sequência de dias seguidos)."""
    longest = current = 0
    for count in counts:
        current = current + 1 if count else 0
        longest = max(longest, current)
    return sum(1 for count in counts if count), longest


def pr_types(titles):
    """Total de PRs em cada eixo de PR_TYPES; o que não segue o padrão fica de fora."""
    found = Counter(
        match[1].lower() for title in titles if (match := re.match(r"(\w+)(?:\([^)]*\))?!?:", title))
    )
    return [found[kind] for kind in PR_TYPES]


def overview_svg(c, t, by_repo, days, commits, prs, titles):
    """by_repo: lista de (repositório, commits + PRs), do maior para o menor."""
    most = max((count for _, count in by_repo), default=1)
    left = [f'<text x="24" y="122" font-weight="600">{t["by_repo"]}</text>']
    for i, (name, count) in enumerate(by_repo[:4]):
        y = 156 + i * 44
        left.append(
            f'<text x="24" y="{y}">{escape(name)}</text>'
            f'<text x="390" y="{y}" text-anchor="end">{count}</text>'
            f'<rect x="24" y="{y + 8}" width="{max(2, count / most * 366):.1f}" height="8" rx="3" '
            f'fill="{c["code"]}"/>'
        )
    if len(by_repo) > 4:
        left.append(f'<text x="24" y="336" fill="{c["muted"]}">{t["more_repos"].format(len(by_repo) - 4)}</text>')
    active, longest = streaks(days)
    share = round(percent(commits, commits + prs))
    mix = f"{share}% / {100 - share}%" if commits + prs else "0% / 0%"
    for i, (label, value) in enumerate(
        zip(t["metrics"], [active, t["days"].format(longest), mix], strict=True)
    ):
        left.append(
            f'<text x="24" y="{378 + i * 30}">{label}</text>'
            f'<text x="390" y="{378 + i * 30}" text-anchor="end" font-weight="600">{value}</text>'
        )

    counts, cx, cy, radius = pr_types(titles), 648, 284, 100
    top = max(max(counts), 1)

    def point(i, r):
        angle = math.radians(-90 + i * 360 / len(counts))
        return cx + r * math.cos(angle), cy + r * math.sin(angle)

    def polygon(radii, style):
        points = " ".join("{:.1f},{:.1f}".format(*point(i, r)) for i, r in enumerate(radii))
        return f'<polygon points="{points}" {style}/>'

    grid = f'fill="none" stroke="{c["line"]}" stroke-width="1.5"'
    right = [f'<text x="{cx}" y="122" text-anchor="middle" font-weight="600">{t["by_type"].format(len(titles))}</text>']
    right += [polygon([radius * f] * len(counts), grid) for f in (0.5, 1)]
    radii = [radius * count / top for count in counts]
    right.append(
        polygon(radii, f'fill="{c["code"]}" fill-opacity=".25" stroke="{c["code"]}" stroke-width="2.5"')
    )
    for i, (label, count) in enumerate(zip(t["types"], counts, strict=True)):
        x, y = point(i, radius + 18)
        anchor = "middle" if abs(x - cx) < 1 else "start" if x > cx else "end"
        y += -18 if i == 0 else 4
        dot_x, dot_y = point(i, radii[i])
        right.append(
            f'<circle cx="{dot_x:.1f}" cy="{dot_y:.1f}" r="5" fill="{c["code"]}" stroke="{c["bg"]}" stroke-width="2"/>'
            f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}">{label}'
            f'<tspan x="{x:.1f}" dy="21" font-weight="600">{percent(count, len(titles)):.0f}%</tspan></text>'
        )
    other = percent(len(titles) - sum(counts), len(titles))
    right.append(
        f'<text x="{cx}" y="438" text-anchor="middle" fill="{c["muted"]}">{t["other_types"].format(round(other))}</text>'
    )
    return card(c, 880, 460, t["overview"], t["overview_note"], "".join(left + right))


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
    repos = {repo["name"]: repo for repo in user["repositories"]["nodes"]}
    adrs = [
        (repo, path, latest_adr(fetch(f"https://raw.githubusercontent.com/{USER}/{repo}/HEAD/{path}")))
        for repo, (_, path) in PROJECTS.items()
        if path
    ]
    contributions = user["contributionsCollection"]
    calendar = contributions["contributionCalendar"]
    weeks = [
        (week["contributionDays"][0]["date"], sum(d["contributionCount"] for d in week["contributionDays"]))
        for week in calendar["weeks"]
    ]
    days = [d["contributionCount"] for week in calendar["weeks"] for d in week["contributionDays"]]
    commits = public_counts(contributions["commits"])
    prs = public_counts(user["prs"]["byRepo"])
    by_repo = (commits + prs).most_common()
    total, count = calendar["totalContributions"], merged["issueCount"]
    stars = sum(repo["stargazerCount"] for repo in repos.values())
    stats = [stars, commits.total(), opened, count, len(by_repo)]
    level, percentile = grade(
        commits=commits.total(),
        prs=opened,
        issues=data["issues"]["issueCount"],
        reviews=public_counts(user["prs"]["reviews"]).total(),
        stars=stars,
        followers=user["followers"]["totalCount"],
    )
    shares = language_shares(repos)
    titles = [pr["title"] for pr in merged["nodes"]]

    # O Medium às vezes bloqueia servidores: nesse caso, a lista atual fica como está.
    try:
        articles = medium_list(fetch("https://medium.com/feed/@lucasharada51"))
    except (OSError, ET.ParseError, ValueError) as error:
        articles = None
        print(f"::warning::Artigos do Medium não atualizados: {error}")

    # Monta tudo antes de gravar: se algo falhar, a página atual continua intacta.
    outputs = {}
    for lang, t in TEXT.items():
        readme_path = ROOT / t["readme"]
        readme = readme_path.read_text(encoding="utf-8")
        sections = {
            "repos": repos_table(repos, t),
            "prs": merged_list(merged["nodes"][:5], t),
            "notas": notes_list(adrs),
        }
        if articles:
            sections["artigos"] = articles
        for name, content in sections.items():
            readme = replace_section(readme, name, content)
        outputs[readme_path] = readme
        for theme, c in THEMES.items():
            cards = {
                "hero": hero_svg(c, t),
                "stats": stats_svg(c, t, stats, level, percentile),
                "languages": languages_svg(c, t, shares),
                "overview": overview_svg(c, t, by_repo, days, commits.total(), prs.total(), titles),
                "activity": activity_svg(c, t, weeks, total, count),
            }
            for name, svg in cards.items():
                outputs[ROOT / f"assets/{name}-{lang}-{theme}.svg"] = svg

    (ROOT / "assets").mkdir(exist_ok=True)
    for path, content in outputs.items():
        path.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

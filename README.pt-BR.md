<p align="right"><a href="https://github.com/Huarada"><img src="assets/switch-pt.svg" width="110" alt="Idioma atual: português. Clique para ver em inglês (switch to English)."></a></p>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-pt-dark.svg"><img src="assets/hero-pt-light.svg" width="100%" alt="Lucas Harada, engenheiro back-end e integração de IA. O banner alterna entre quatro áreas: IA generativa, back-end, nuvem e entrega, e integrações."></picture>

Lucas Harada é engenheiro back-end e trabalha com integração de IA. É formado em Engenharia Elétrica pela [Escola Politécnica da USP](https://www.poli.usp.br/), com ênfase em Eletrônica e Sistemas Computacionais, e foi membro do Turing USP, grupo de IA e ciência de dados.

## Sobre mim

- Faço APIs, serviços na nuvem e agentes de IA que usam LLMs com tool calling.
- Estou sempre me aperfeiçoando em **IA integrada a produtos e sistemas**.
- Gosto de problemas em que dá para medir se a solução funcionou.
- Registro minhas decisões técnicas em [ADRs](#notas-de-desenvolvimento) e escrevo [artigos no Medium](#artigos-no-medium).
- Conheça meu [portfólio](https://huarada.github.io/) ou a [versão Pokémon](https://huarada.github.io/PortfolioPokemon/).

## IA integrada a produtos

Nos meus projetos, o LLM é uma parte do produto. O código prepara os dados, o modelo interpreta e, quando o projeto exige, um validador confere a resposta antes de exibi-la. Clique em uma habilidade para ver onde a usei.

<details>
<summary><b>Agentes e orquestração de LLMs</b></summary>

Uso Google ADK, LangChain, OpenAI e Gemini no [ProfessorVGC](https://github.com/Huarada/professor-VGC), que permite trocar a orquestração e o provedor do modelo.
</details>

<details>
<summary><b>RAG e respostas com fontes</b></summary>

O copiloto do [FLAMSA](https://github.com/Huarada/FLAMSA) busca informações em 2.390 trechos de documentos científicos. Cada afirmação precisa citar uma fonte, e as que falham na validação não aparecem.
</details>

<details>
<summary><b>Agentes de voz em tempo real</b></summary>

O [Vocal Stress Co-Pilot](https://github.com/Huarada/vocal-stress-copilot) usa AssemblyAI, WebSockets e tool calling. O agente que entrevista não vê as pontuações, e um segundo agente as explica ao revisor.
</details>

<details>
<summary><b>Avaliação de respostas</b></summary>

Testei o ProfessorVGC em 40 partidas reais. A acurácia das afirmações subiu de 52% para 61% (p = 0,013, teste exato de Fisher), e as afirmações sobre jogadas que não existiram caíram de 87 para 11.
</details>

## Back-end, nuvem e integrações

Trabalho principalmente com Python, e também com Java e SQL. Na Casa dos Ventos, fui estagiário em engenharia de software (nov. de 2024 a dez. de 2025) e analista de tecnologia (jan. a out. de 2026).

<details>
<summary><b>APIs e arquitetura</b></summary>

Uso FastAPI, Pydantic, Clean Architecture e pytest. No [ProfessorVGC](https://github.com/Huarada/professor-VGC), o back-end em Python se comunica com uma calculadora em Node.js.
</details>

<details>
<summary><b>Nuvem e processamento assíncrono</b></summary>

O ProfessorVGC usa Cloud Run, Cloud Tasks, Firestore e Docker. Na Casa dos Ventos, criei no Cloud Run um serviço que liga o CRM a um gerador de PDF. Montar uma proposta levava 30 minutos e passou a levar 5 segundos.
</details>

<details>
<summary><b>Salesforce, SAP e WhatsApp</b></summary>

- Desenvolvi back-end em Apex e SOQL para automatizar processos comerciais no Salesforce.
- Conectei um chatbot à API do SAP para enviar faturas em PDF.
- Liguei o WhatsApp ao Salesforce em um fluxo para eventos, que captou mais de 300 leads qualificados em um único evento.
</details>

<details>
<summary><b>Extração e validação de dados</b></summary>

O [FinStatement](https://github.com/Huarada/finstatement) lê PDFs de resultados da B3, valida os números e limita a análise do LLM ao que foi extraído. A análise de cada relatório caiu de 3 horas para 30 segundos.
</details>

## Tech stack

Trabalho com:<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/stack-main-dark.svg"><img src="assets/icons/stack-main-light.svg"  alt="Python, Java, FastAPI, Node.js, TensorFlow, Google Cloud, AWS, Docker, GitHub Actions e Git"></picture>

Também uso:<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/stack-also-dark.svg"><img src="assets/icons/stack-also-light.svg"  alt="React, TypeScript, C e C++"></picture>

## Ferramentas e plataformas

<p>
<img src="assets/icons/badge-langchain.svg" alt="LangChain">
<img src="assets/icons/badge-langgraph.svg" alt="LangGraph">
<img src="assets/icons/badge-google-adk.svg" alt="Google ADK">
<img src="assets/icons/badge-openai.svg" alt="OpenAI">
<img src="assets/icons/badge-gemini.svg" alt="Gemini">
<img src="assets/icons/badge-assemblyai.svg" alt="AssemblyAI">
<img src="assets/icons/badge-pydantic.svg" alt="Pydantic">
<img src="assets/icons/badge-pytest.svg" alt="pytest">
<img src="assets/icons/badge-streamlit.svg" alt="Streamlit">
<img src="assets/icons/badge-salesforce.svg" alt="Salesforce">
</p>

## Conquistas dos repositórios

Veja também os apps do [ProfessorVGC](https://professorvgc-343221942380.us-central1.run.app/) e do [FLAMSA](https://www.flamsa.earth), feito para o NASA Space Apps 2026.

<!-- repos:start -->
| Projeto | Marco | Estrelas | PRs mescladas | Último push | CI |
|---|---|--:|--:|---|---|
| [professor-VGC](https://github.com/Huarada/professor-VGC) | Nenhum intervalo excluiu o valor real: 7.920 de 7.920 em séries simuladas | 0 | 92 | 28/11/2026 | [![CI: professor-VGC](https://github.com/Huarada/professor-VGC/actions/workflows/ci.yml/badge.svg)](https://github.com/Huarada/professor-VGC/actions/workflows/ci.yml) |
| [FLAMSA](https://github.com/Huarada/FLAMSA) | 1.615 registros curados de 15 investigações da NASA | 0 | 0 | 15/11/2026 | Sem CI |
| [vocal-stress-copilot](https://github.com/Huarada/vocal-stress-copilot) | Agente de voz entregue no hackathon da AssemblyAI | 1 | 0 | 26/09/2026 | [![CI: vocal-stress-copilot](https://github.com/Huarada/vocal-stress-copilot/actions/workflows/tests.yml/badge.svg)](https://github.com/Huarada/vocal-stress-copilot/actions/workflows/tests.yml) |
| [finstatement](https://github.com/Huarada/finstatement) | De 3 horas para 30 segundos por relatório de RI | 8 | 0 | 03/04/2026 | Sem CI |
<!-- repos:end -->

No GitHub, também tenho as [conquistas](https://github.com/Huarada?tab=achievements) Pull Shark, Pair Extraordinaire e Quickdraw.

## Estatísticas do GitHub

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-pt-dark.svg"><img src="assets/stats-pt-light.svg" width="410" alt="Estatísticas públicas do GitHub: estrelas, commits, PRs criadas e mescladas, repositórios ativos e uma nota pela fórmula do GitHub Readme Stats."></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/languages-pt-dark.svg"><img src="assets/languages-pt-light.svg" width="410" alt="Linguagens mais usadas nos quatro projetos em destaque, por tamanho do código."></picture>

## Visão geral da atividade

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/overview-pt-dark.svg"><img src="assets/overview-pt-light.svg" width="100%" alt="Commits e PRs por repositório, dias ativos, maior sequência, proporção entre commits e PRs e um radar com os tipos das últimas PRs mescladas."></picture>

## Atividade e pull requests

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/activity-pt-dark.svg"><img src="assets/activity-pt-light.svg" width="100%" alt="Gráfico de contribuições por semana nos últimos 12 meses, com o total do período e o número de pull requests públicas mescladas."></picture>

### Últimas PRs mescladas

<!-- prs:start -->
- [test(bo1): pass/fail checkup of the six coaching fixes on every downloaded game](https://github.com/Huarada/professor-VGC/pull/113)<br><sub>Huarada/professor-VGC, mesclada em 28/11/2026</sub>
- [feat(testbench): pick fresh public replays from any folder (--fresh-dir)](https://github.com/Huarada/professor-VGC/pull/112)<br><sub>Huarada/professor-VGC, mesclada em 27/11/2026</sub>
- [fix(bo1): keep the turning-point section out of answers whose question does not ask for it](https://github.com/Huarada/professor-VGC/pull/111)<br><sub>Huarada/professor-VGC, mesclada em 27/11/2026</sub>
- [fix(bo1): check advice against the engine and apply the human review to unreviewed games](https://github.com/Huarada/professor-VGC/pull/110)<br><sub>Huarada/professor-VGC, mesclada em 27/11/2026</sub>
- [fix(bo1): suggest a switch only when the switch-in keeps more than half its HP against either opponent](https://github.com/Huarada/professor-VGC/pull/109)<br><sub>Huarada/professor-VGC, mesclada em 27/11/2026</sub>
<!-- prs:end -->

## Notas de desenvolvimento

Estes são os ADRs (Architecture Decision Records) mais recentes de cada projeto:

<!-- notas:start -->
- **professor-VGC**, ADR 088: [A pass/fail checkup of the six BO1 coaching fixes over every downloaded game](https://github.com/Huarada/professor-VGC/blob/HEAD/ADR.md#adr-088---a-passfail-checkup-of-the-six-bo1-coaching-fixes-over-every-downloaded-game)
- **FLAMSA**, ADR 0190: [Publish and verify finite research attention pulses](https://github.com/Huarada/FLAMSA/blob/HEAD/docs/ADR.md#adr-0190---publish-and-verify-finite-research-attention-pulses)
- **vocal-stress-copilot**, ADR 053: [Pin dependency versions and add a GitHub Actions CI workflow](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ADR.md#adr-053--pin-dependency-versions-and-add-a-github-actions-ci-workflow)
<!-- notas:end -->

## Artigos no Medium

<!-- artigos:start -->
- [How Fixing One Bug Made Me Question My Entire Architecture — Building an AI Agent for Pokémon VGC](https://medium.com/@lucasharada51/how-fixing-one-bug-made-me-question-my-entire-architecture-building-an-ai-agent-for-pok%C3%A9mon-vgc-e98f6bcafec8)
<!-- artigos:end -->

## Certificações e reconhecimentos

- [Google Cloud Associate Cloud Engineer](https://www.credly.com/badges/2ea0ff0a-ae56-4534-abdd-8770d6334add)
- Salesforce Certified Agentforce Specialist
- [CS50x, de Harvard](https://drive.google.com/file/d/1hzwB-6B2PukLjwIu-f4EKWo2dIxhA9f1/view)
- Bronze na TalTech Physics Cup 2019
- Prata na Olimpíada Brasileira de Física em 2016, 2017 e 2019

## Redes

<a href="https://huarada.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/portfolio-dark.svg"><img src="assets/icons/portfolio-light.svg" height="36" alt="Portfólio"></picture></a>&nbsp;&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eng-lucas-harada"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/linkedin-dark.svg"><img src="assets/icons/linkedin-light.svg" height="36" alt="LinkedIn"></picture></a>&nbsp;&nbsp;&nbsp;
<a href="https://medium.com/@lucasharada51"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/medium-dark.svg"><img src="assets/icons/medium-light.svg" height="36" alt="Medium"></picture></a>&nbsp;&nbsp;&nbsp;
<a href="https://www.kaggle.com/huarada"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/kaggle-dark.svg"><img src="assets/icons/kaggle-light.svg" height="36" alt="Kaggle"></picture></a>&nbsp;&nbsp;&nbsp;
<a href="https://stackoverflow.com/users/23512309/huarada"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/stackoverflow-dark.svg"><img src="assets/icons/stackoverflow-light.svg" height="36" alt="Stack Overflow"></picture></a>

---

<sub>Os dados dos repositórios, as estatísticas, as PRs, os ADRs, os artigos e os gráficos são verificados todos os dias por [um script em Python](scripts/build_profile.py) no [GitHub Actions](.github/workflows/update-profile.yml). Ícones: [Skill Icons](https://github.com/tandpfun/skill-icons), [Simple Icons](https://simpleicons.org/), [Material Design Icons](https://pictogrammers.com/library/mdi/), [Font Awesome](https://fontawesome.com/) (CC BY 4.0) e [Shields.io](https://shields.io/).</sub>

<p align="right"><a href="README.pt-BR.md"><img src="assets/switch-en.svg" width="110" alt="Current language: English. Click for Portuguese (mudar para português)."></a></p>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-dark.svg"><img src="assets/hero-en-light.svg" width="100%" alt="Lucas Harada, back-end engineer working on AI integration. The banner cycles through four areas: generative AI, back-end, cloud and delivery, and integrations."></picture>

Lucas Harada is a back-end engineer working on AI integration. He holds a degree in Electrical Engineering, with an emphasis on Electronics and Computer Systems, from the [Polytechnic School of the University of São Paulo (USP)](https://www.poli.usp.br/), and was a member of Turing USP, an AI and data science group.

## About me

- I build APIs, cloud services and AI agents that use LLMs with tool calling.
- I'm always improving at **building AI into products and systems**.
- I like problems where you can measure whether the solution worked.
- I record technical decisions in [ADRs](#development-notes) and write [articles on Medium](#medium-articles).
- Visit my [portfolio](https://huarada.github.io/) or its [Pokémon version](https://huarada.github.io/PortfolioPokemon/).

## AI built into products

In my projects, the LLM is one part of the product. Code prepares the data, the model interprets it and, when the project calls for it, a validator checks the answer before it is shown. Click a skill to see where I used it.

<details>
<summary><b>Agents and LLM orchestration</b></summary>

I use Google ADK, LangChain, OpenAI and Gemini in [ProfessorVGC](https://github.com/Huarada/professor-VGC), where both the orchestration and the model provider can be swapped.
</details>

<details>
<summary><b>RAG and answers with sources</b></summary>

The [FLAMSA](https://github.com/Huarada/FLAMSA) copilot searches 2,390 passages from scientific documents. Every claim must cite a source, and claims that fail validation are not shown.
</details>

<details>
<summary><b>Real-time voice agents</b></summary>

[Vocal Stress Co-Pilot](https://github.com/Huarada/vocal-stress-copilot) uses AssemblyAI, WebSockets and tool calling. The interviewing agent cannot see the scores, and a second agent explains them to the reviewer.
</details>

<details>
<summary><b>Evaluating answers</b></summary>

I tested ProfessorVGC on 40 real matches. Claim accuracy rose from 52% to 61% (p = 0.013, Fisher's exact test), and claims about moves that never happened fell from 87 to 11.
</details>

## Back-end, cloud and integrations

I work mainly with Python, and also with Java and SQL. At Casa dos Ventos, I was a software engineering intern (Nov 2024 to Dec 2025) and a technology analyst (Jan to Oct 2026).

<details>
<summary><b>APIs and architecture</b></summary>

I use FastAPI, Pydantic, Clean Architecture and pytest. In [ProfessorVGC](https://github.com/Huarada/professor-VGC), the Python back end communicates with a Node.js calculator.
</details>

<details>
<summary><b>Cloud and asynchronous processing</b></summary>

ProfessorVGC uses Cloud Run, Cloud Tasks, Firestore and Docker. At Casa dos Ventos, I built a Cloud Run service that connects the CRM to a PDF generator. Preparing a proposal used to take 30 minutes and now takes 5 seconds.
</details>

<details>
<summary><b>Salesforce, SAP and WhatsApp</b></summary>

- I built Apex and SOQL back ends to automate sales processes in Salesforce.
- I connected a chatbot to the SAP API to send invoices as PDFs.
- I connected WhatsApp to Salesforce in an event flow that captured more than 300 qualified leads at a single event.
</details>

<details>
<summary><b>Data extraction and validation</b></summary>

[FinStatement](https://github.com/Huarada/finstatement) reads earnings PDFs from companies listed on B3, Brazil's stock exchange. It validates the numbers and limits the LLM's analysis to the extracted data. Analyzing each report went from 3 hours to 30 seconds.
</details>

## Tech stack

I work with:<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/stack-main-dark.svg"><img src="assets/icons/stack-main-light.svg"  alt="Python, Java, FastAPI, Node.js, TensorFlow, Google Cloud, AWS, Docker, GitHub Actions and Git"></picture>

I also use:<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/stack-also-dark.svg"><img src="assets/icons/stack-also-light.svg"  alt="React, TypeScript, C and C++"></picture>

## Tools and platforms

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

## Repository highlights

You can also try [ProfessorVGC](https://professorvgc-343221942380.us-central1.run.app/) and [FLAMSA](https://www.flamsa.earth), built for NASA Space Apps 2026.

<!-- repos:start -->
| Project | Milestone | Stars | Merged PRs | Last push | CI |
|---|---|--:|--:|---|---|
| [professor-VGC](https://github.com/Huarada/professor-VGC) | No range excluded the true value: 7,920 of 7,920 in simulated series | 0 | 92 | Nov 28, 2026 | [![CI: professor-VGC](https://github.com/Huarada/professor-VGC/actions/workflows/ci.yml/badge.svg)](https://github.com/Huarada/professor-VGC/actions/workflows/ci.yml) |
| [FLAMSA](https://github.com/Huarada/FLAMSA) | 1,615 curated records from 15 NASA investigations | 0 | 0 | Nov 15, 2026 | No CI |
| [vocal-stress-copilot](https://github.com/Huarada/vocal-stress-copilot) | Voice agent submitted to the AssemblyAI hackathon | 1 | 0 | Sep 26, 2026 | [![CI: vocal-stress-copilot](https://github.com/Huarada/vocal-stress-copilot/actions/workflows/tests.yml/badge.svg)](https://github.com/Huarada/vocal-stress-copilot/actions/workflows/tests.yml) |
| [finstatement](https://github.com/Huarada/finstatement) | From 3 hours to 30 seconds per investor relations report | 8 | 0 | Apr 3, 2026 | No CI |
<!-- repos:end -->

On GitHub, I have also earned the Pull Shark, Pair Extraordinaire and Quickdraw [achievements](https://github.com/Huarada?tab=achievements).

## GitHub stats

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-en-dark.svg"><img src="assets/stats-en-light.svg" width="410" alt="Public GitHub stats: stars, commits, PRs opened and merged, active repositories, and a grade from the GitHub Readme Stats formula."></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/languages-en-dark.svg"><img src="assets/languages-en-light.svg" width="410" alt="Most used languages in the four featured projects, by code size."></picture>

## Activity overview

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/overview-en-dark.svg"><img src="assets/overview-en-light.svg" width="100%" alt="Commits and PRs by repository, active days, longest streak, the split between commits and PRs, and a radar chart of the latest merged PRs by type."></picture>

## Activity and pull requests

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/activity-en-dark.svg"><img src="assets/activity-en-light.svg" width="100%" alt="Contributions per week over the last 12 months, with the total and the number of public pull requests merged."></picture>

### Latest merged PRs

<!-- prs:start -->
- [test(bo1): pass/fail checkup of the six coaching fixes on every downloaded game](https://github.com/Huarada/professor-VGC/pull/113)<br><sub>Huarada/professor-VGC, merged on Nov 28, 2026</sub>
- [feat(testbench): pick fresh public replays from any folder (--fresh-dir)](https://github.com/Huarada/professor-VGC/pull/112)<br><sub>Huarada/professor-VGC, merged on Nov 27, 2026</sub>
- [fix(bo1): keep the turning-point section out of answers whose question does not ask for it](https://github.com/Huarada/professor-VGC/pull/111)<br><sub>Huarada/professor-VGC, merged on Nov 27, 2026</sub>
- [fix(bo1): check advice against the engine and apply the human review to unreviewed games](https://github.com/Huarada/professor-VGC/pull/110)<br><sub>Huarada/professor-VGC, merged on Nov 27, 2026</sub>
- [fix(bo1): suggest a switch only when the switch-in keeps more than half its HP against either opponent](https://github.com/Huarada/professor-VGC/pull/109)<br><sub>Huarada/professor-VGC, merged on Nov 27, 2026</sub>
<!-- prs:end -->

## Development notes

These are the latest ADRs (Architecture Decision Records) from each project:

<!-- notas:start -->
- **professor-VGC**, ADR 088: [A pass/fail checkup of the six BO1 coaching fixes over every downloaded game](https://github.com/Huarada/professor-VGC/blob/HEAD/ADR.md#adr-088---a-passfail-checkup-of-the-six-bo1-coaching-fixes-over-every-downloaded-game)
- **FLAMSA**, ADR 0190: [Publish and verify finite research attention pulses](https://github.com/Huarada/FLAMSA/blob/HEAD/docs/ADR.md#adr-0190---publish-and-verify-finite-research-attention-pulses)
- **vocal-stress-copilot**, ADR 053: [Pin dependency versions and add a GitHub Actions CI workflow](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ADR.md#adr-053--pin-dependency-versions-and-add-a-github-actions-ci-workflow)
<!-- notas:end -->

## Medium articles

<!-- artigos:start -->
- [How Fixing One Bug Made Me Question My Entire Architecture — Building an AI Agent for Pokémon VGC](https://medium.com/@lucasharada51/how-fixing-one-bug-made-me-question-my-entire-architecture-building-an-ai-agent-for-pok%C3%A9mon-vgc-e98f6bcafec8)
<!-- artigos:end -->

## Certifications and awards

- [Google Cloud Associate Cloud Engineer](https://www.credly.com/badges/2ea0ff0a-ae56-4534-abdd-8770d6334add)
- Salesforce Certified Agentforce Specialist
- [CS50x, from Harvard](https://drive.google.com/file/d/1hzwB-6B2PukLjwIu-f4EKWo2dIxhA9f1/view)
- Bronze medal, TalTech Physics Cup 2019
- Silver medal, Brazilian Physics Olympiad (2016, 2017 and 2019)

## Find me online

<a href="https://huarada.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/portfolio-dark.svg"><img src="assets/icons/portfolio-light.svg" height="36" alt="Portfolio"></picture></a>&nbsp;&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eng-lucas-harada"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/linkedin-dark.svg"><img src="assets/icons/linkedin-light.svg" height="36" alt="LinkedIn"></picture></a>&nbsp;&nbsp;&nbsp;
<a href="https://medium.com/@lucasharada51"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/medium-dark.svg"><img src="assets/icons/medium-light.svg" height="36" alt="Medium"></picture></a>&nbsp;&nbsp;&nbsp;
<a href="https://www.kaggle.com/huarada"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/kaggle-dark.svg"><img src="assets/icons/kaggle-light.svg" height="36" alt="Kaggle"></picture></a>&nbsp;&nbsp;&nbsp;
<a href="https://stackoverflow.com/users/23512309/huarada"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/icons/stackoverflow-dark.svg"><img src="assets/icons/stackoverflow-light.svg" height="36" alt="Stack Overflow"></picture></a>

---

<sub>Repository data, stats, PRs, ADRs, articles and charts are checked daily by [a Python script](scripts/build_profile.py) running on [GitHub Actions](.github/workflows/update-profile.yml). Icons: [Skill Icons](https://github.com/tandpfun/skill-icons), [Simple Icons](https://simpleicons.org/), [Material Design Icons](https://pictogrammers.com/library/mdi/), [Font Awesome](https://fontawesome.com/) (CC BY 4.0) and [Shields.io](https://shields.io/).</sub>

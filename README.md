<p align="right"><b>English</b> · <a href="README.pt-BR.md">Português</a></p>

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-en-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-en-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-en-dark.svg">
  <img src="assets/hero-en-light.svg" width="100%" alt="Lucas Harada. Back-end engineering and AI integration. APIs, agents and cloud services, built around validation and measurable results.">
</picture>

I'm a back-end engineer focused on AI integration. I build APIs, cloud services and agents with response validation. I hold a degree in Electrical Engineering from [Poli-USP](https://www.poli.usp.br/), with an emphasis on Electronics and Computer Systems, and was a member of Turing USP.

**[Portfolio](https://huarada.github.io/) · [LinkedIn](https://www.linkedin.com/in/eng-lucas-harada) · [Medium](https://medium.com/@lucasharada51)**

## Featured projects

<!-- repos:start -->
### ProfessorVGC · Evidence-based battle analysis

Reconstructs Pokémon VGC replays, calculates damage and constrains hidden stat investment before an LLM explains the evidence.

**Evidence:** Historical explanation benchmark: claim accuracy rose from **52% to 61% over 40 matches**. This evaluates archived explanations, not current spread inference. [Method and context](https://github.com/Huarada/professor-VGC/blob/HEAD/docs/validation-evidence.md)

<sub>Python · FastAPI · Node.js · Google ADK · Cloud Run</sub>

[Code](https://github.com/Huarada/professor-VGC) · [Documentation](https://github.com/Huarada/professor-VGC/blob/HEAD/docs/bo3-inference/README.md) · [Try the app](https://professorvgc-343221942380.us-central1.run.app/)

### FLAMSA · Scientific data and source-grounded answers

Explores NASA combustion investigations with deterministic ranking, document retrieval and citation validation. Built for NASA Space Apps 2026.

**Evidence:** **1,615 curated records from 15 investigations**, plus 2,390 searchable passages from 20 scientific documents. [Method and context](https://github.com/Huarada/FLAMSA/blob/HEAD/README.md#4-nasa-data-and-how-we-use-it)

<sub>Python · LangChain · LangGraph · RAG · Data validation</sub>

[Code](https://github.com/Huarada/FLAMSA) · [Documentation](https://github.com/Huarada/FLAMSA/blob/HEAD/docs/specs/ai-orchestration-contracts.md) · [Try the app](https://www.flamsa.earth)

### Vocal Stress Co-Pilot · Real-time voice agents

Connects transcription, acoustic signals and two agents: the interviewer cannot access scores; a separate analyst explains evidence to a human reviewer.

**Evidence:** **Two agents with separate access to evidence**, implemented for the AssemblyAI hackathon. Voice signals describe arousal, not whether someone is telling the truth. [Method and context](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ADR.md#adr-002)

<sub>Python · AssemblyAI · WebSockets · Tool calling</sub>

[Code](https://github.com/Huarada/vocal-stress-copilot) · [Documentation](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ARCHITECTURE.md)

### FinStatement · Financial reports into structured data

Extracts financial statements from text-based PDFs, calculates metrics and exports spreadsheets, with optional LLM analysis grounded in the extracted numbers.

**Evidence:** The documented flow extracts data in **about 2 seconds**, with optional AI analysis adding **20–30 seconds**. [Method and context](https://github.com/Huarada/finstatement/blob/HEAD/README.md#como-usar)

<sub>Python · PDF extraction · REST APIs · LLM integration</sub>

[Code](https://github.com/Huarada/finstatement) · [Documentation](https://github.com/Huarada/finstatement/blob/HEAD/README.md)
<!-- repos:end -->

## Experience and results

**Casa dos Ventos** — Technology analyst · Jan–Oct 2026<br>
Software engineering intern · Nov 2024–Dec 2025

- **From 30 minutes to 5 seconds:** built a Cloud Run service connecting the CRM to a PDF generator for commercial proposals.
- **Over 300 qualified leads at one event:** connected WhatsApp and Salesforce in a lead capture workflow.
- **Integrations and automation:** developed Apex and SOQL back ends and connected a chatbot to the SAP API to deliver invoice PDFs.

These figures describe the results I observed in those workflows.

## Core stack

- **Back-end:** Python, FastAPI, Pydantic, Java, SQL and Node.js.
- **Applied AI:** Google ADK, LangChain, LangGraph, OpenAI, Gemini, RAG and AssemblyAI.
- **Cloud and quality:** Google Cloud, Cloud Run, Cloud Tasks, Firestore, AWS, Docker, GitHub Actions and pytest.
- **Integrations:** Salesforce, Apex, SOQL, SAP, REST APIs and WebSockets.
- **Interfaces and experimentation:** React, TypeScript, Streamlit and TensorFlow.

## Education and certifications

- Electrical Engineering — [Polytechnic School, University of São Paulo](https://www.poli.usp.br/).
- [Google Cloud Associate Cloud Engineer](https://www.credly.com/badges/2ea0ff0a-ae56-4534-abdd-8770d6334add).
- Salesforce Certified Agentforce Specialist.
- [CS50x — Harvard](https://drive.google.com/file/d/1hzwB-6B2PukLjwIu-f4EKWo2dIxhA9f1/view).

<details>
<summary>Academic awards</summary>

- Bronze medal, TalTech Physics Cup 2019.
- Silver medal, Brazilian Physics Olympiad (2016, 2017 and 2019).

</details>

## Writing and engineering decisions

I document decisions, alternatives and limitations alongside the code. Selected reading:

- **ProfessorVGC:** [architecture and the boundary between calculation and explanation](https://github.com/Huarada/professor-VGC/blob/HEAD/docs/architecture.md).
- **FLAMSA:** [orchestration contracts and answer validation](https://github.com/Huarada/FLAMSA/blob/HEAD/docs/specs/ai-orchestration-contracts.md).
- **Vocal Stress Co-Pilot:** [ADR 002 — two agents, with the interviewer blind to scores](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ADR.md#adr-002).

### On Medium

<!-- artigos:start -->
- [How Fixing One Bug Made Me Question My Entire Architecture — Building an AI Agent for Pokémon VGC](https://medium.com/@lucasharada51/how-fixing-one-bug-made-me-question-my-entire-architecture-building-an-ai-agent-for-pok%C3%A9mon-vgc-e98f6bcafec8)
<!-- artigos:end -->

## Engineering activity

<details>
<summary>Public stats, latest PRs and ADRs</summary>

These counts show public activity. The projects above provide context and evidence of the work.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-en-dark.svg"><img src="assets/stats-en-light.svg" width="440" alt="Public activity counts: commits, PRs opened and merged, and active repositories."></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/activity-en-dark.svg"><img src="assets/activity-en-light.svg" width="100%" alt="Public contributions per week over the last 12 months."></picture>

### Latest merged PRs

<!-- prs:start -->
- [feat(lookup): code-written answer to "which Pokemon should I replace?" with Smogon quotes (ADR-133)](https://github.com/Huarada/professor-VGC/pull/165)<br><sub>Huarada/professor-VGC, merged on Dec 3, 2026</sub>
- [fix(review): key-play reasons say how sure a knockout was and what it changed; team questions leave the review (ADR-132)](https://github.com/Huarada/professor-VGC/pull/164)<br><sub>Huarada/professor-VGC, merged on Dec 3, 2026</sub>
- [feat(web): React is the product; show warnings and bound evidence there (ADR-131)](https://github.com/Huarada/professor-VGC/pull/163)<br><sub>Huarada/professor-VGC, merged on Dec 3, 2026</sub>
<!-- prs:end -->

### Latest ADRs

<!-- notas:start -->
- **professor-VGC**, ADR 133: [A code-written answer to "which Pokemon should I replace?", with Smogon quotes](https://github.com/Huarada/professor-VGC/blob/HEAD/ADR.md#adr-133--a-code-written-answer-to-which-pokemon-should-i-replace-with-smogon-quotes)
- **FLAMSA**, ADR 0190: [Publish and verify finite research attention pulses](https://github.com/Huarada/FLAMSA/blob/HEAD/docs/ADR.md#adr-0190---publish-and-verify-finite-research-attention-pulses)
- **vocal-stress-copilot**, ADR 053: [Pin dependency versions and add a GitHub Actions CI workflow](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ADR.md#adr-053--pin-dependency-versions-and-add-a-github-actions-ci-workflow)
<!-- notas:end -->

</details>

## Contact and other links

[LinkedIn](https://www.linkedin.com/in/eng-lucas-harada) · [Portfolio](https://huarada.github.io/) · [Pokémon portfolio](https://huarada.github.io/PortfolioPokemon/) · [Kaggle](https://www.kaggle.com/huarada) · [Stack Overflow](https://stackoverflow.com/users/23512309/huarada)

---

<sub>PRs, ADRs, articles and stats are checked daily by [Python](scripts/build_profile.py) on [GitHub Actions](.github/workflows/update-profile.yml). Banner: [editable Figma design](https://www.figma.com/design/fNTg8CP0mbK506Impq0FOV), using Barlow Semi Condensed (OFL). [Maintenance notes](docs/profile-design.md).</sub>

## What I ship

<a href="https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pr-focus-en-dark.svg"><img src="assets/pr-focus-en-light.svg" width="440" alt="Radar of merged pull requests by topic: features, fixes, tests, refactoring and documentation."></picture></a>

Explore the merged PRs by topic:

[Features](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+feat+in%3Atitle&type=pullrequests) ? [Fixes](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+fix+in%3Atitle&type=pullrequests) ? [Tests](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+test+in%3Atitle&type=pullrequests) ? [Refactoring](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+refactor+in%3Atitle&type=pullrequests) ? [Docs](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+docs+in%3Atitle&type=pullrequests)

<p align="right"><a href="README.md">English</a> · <b>Português</b></p>

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/hero-pt-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-pt-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-pt-dark.svg">
  <img src="assets/hero-pt-light.svg" width="100%" alt="Lucas Harada. Engenharia back-end e integração de IA. APIs, agentes e serviços em nuvem, com validação e resultados mensuráveis.">
</picture>

Sou engenheiro back-end com foco em integração de IA. Desenvolvo APIs, serviços em nuvem e agentes com validação de respostas. Sou formado em Engenharia Elétrica pela [Poli-USP](https://www.poli.usp.br/), com ênfase em Eletrônica e Sistemas Computacionais, e fui membro do Turing USP.

**[Portfólio](https://huarada.github.io/) · [LinkedIn](https://www.linkedin.com/in/eng-lucas-harada) · [Medium](https://medium.com/@lucasharada51)**

## Projetos em destaque

<!-- repos:start -->
### ProfessorVGC · Análise de partidas com evidências

Reconstrói replays de Pokémon VGC, calcula dano e restringe o investimento oculto em atributos antes de um LLM explicar as evidências.

**Evidência:** Avaliação histórica de explicações: acurácia de **52% para 61% em 40 partidas**. O teste avalia as explicações arquivadas, não a inferência atual de atributos. [Método e contexto](https://github.com/Huarada/professor-VGC/blob/HEAD/docs/validation-evidence.md)

<sub>Python · FastAPI · Node.js · Google ADK · Cloud Run</sub>

[Código](https://github.com/Huarada/professor-VGC) · [Documentação](https://github.com/Huarada/professor-VGC/blob/HEAD/docs/bo3-inference/README.md) · [Experimentar](https://professorvgc-343221942380.us-central1.run.app/)

### FLAMSA · Dados científicos e respostas com fontes

Explora investigações de combustão da NASA com ranking determinístico, busca em documentos e validação de citações. Feito para o NASA Space Apps 2026.

**Evidência:** **1.615 registros curados de 15 investigações**, além de 2.390 trechos pesquisáveis de 20 documentos científicos. [Método e contexto](https://github.com/Huarada/FLAMSA/blob/HEAD/README.md#4-nasa-data-and-how-we-use-it)

<sub>Python · LangChain · LangGraph · RAG · Validação de dados</sub>

[Código](https://github.com/Huarada/FLAMSA) · [Documentação](https://github.com/Huarada/FLAMSA/blob/HEAD/docs/specs/ai-orchestration-contracts.md) · [Experimentar](https://www.flamsa.earth)

### Vocal Stress Co-Pilot · Agentes de voz em tempo real

Conecta transcrição, sinais acústicos e dois agentes: o entrevistador não acessa as pontuações; um analista separado explica as evidências para revisão humana.

**Evidência:** **Dois agentes com acesso separado às evidências**, implementados para o hackathon da AssemblyAI. Os sinais de voz descrevem ativação emocional, não a veracidade da fala. [Método e contexto](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ADR.md#adr-002)

<sub>Python · AssemblyAI · WebSockets · Tool calling</sub>

[Código](https://github.com/Huarada/vocal-stress-copilot) · [Documentação](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ARCHITECTURE.md)

### FinStatement · De relatórios a dados estruturados

Extrai demonstrações financeiras de PDFs com texto, calcula indicadores e exporta planilhas, com análise opcional por LLM baseada nos números extraídos.

**Evidência:** O fluxo documentado extrai dados em **cerca de 2 segundos**, com **20–30 segundos adicionais** para a análise opcional de IA. [Método e contexto](https://github.com/Huarada/finstatement/blob/HEAD/README.md#como-usar)

<sub>Python · Extração de PDFs · APIs REST · Integração de LLMs</sub>

[Código](https://github.com/Huarada/finstatement) · [Documentação](https://github.com/Huarada/finstatement/blob/HEAD/README.md)
<!-- repos:end -->

## Experiência e resultados

**Casa dos Ventos** — Analista de tecnologia · jan.–out. 2026<br>
Estágio em engenharia de software · nov. 2024–dez. 2025

- **De 30 minutos para 5 segundos:** desenvolvi um serviço no Cloud Run que conecta o CRM a um gerador de PDFs para preparar propostas comerciais.
- **Mais de 300 leads qualificados em um evento:** conectei WhatsApp e Salesforce em um fluxo de captação.
- **Integrações e automação:** desenvolvi back-end em Apex e SOQL e conectei um chatbot à API do SAP para enviar faturas em PDF.

Os números acima descrevem os resultados que observei nesses fluxos de trabalho.

## Stack principal

- **Back-end:** Python, FastAPI, Pydantic, Java, SQL e Node.js.
- **IA aplicada:** Google ADK, LangChain, LangGraph, OpenAI, Gemini, RAG e AssemblyAI.
- **Nuvem e qualidade:** Google Cloud, Cloud Run, Cloud Tasks, Firestore, AWS, Docker, GitHub Actions e pytest.
- **Integrações:** Salesforce, Apex, SOQL, SAP, APIs REST e WebSockets.
- **Interfaces e experimentação:** React, TypeScript, Streamlit e TensorFlow.

## Formação e certificações

- Engenharia Elétrica — [Escola Politécnica da USP](https://www.poli.usp.br/).
- [Google Cloud Associate Cloud Engineer](https://www.credly.com/badges/2ea0ff0a-ae56-4534-abdd-8770d6334add).
- Salesforce Certified Agentforce Specialist.
- [CS50x — Harvard](https://drive.google.com/file/d/1hzwB-6B2PukLjwIu-f4EKWo2dIxhA9f1/view).

<details>
<summary>Reconhecimentos acadêmicos</summary>

- Bronze na TalTech Physics Cup 2019.
- Prata na Olimpíada Brasileira de Física em 2016, 2017 e 2019.

</details>

## Escrita e decisões técnicas

Registro decisões, alternativas e limitações junto do código. Algumas leituras para conhecer meu trabalho:

- **ProfessorVGC:** [arquitetura e separação entre cálculo e explicação](https://github.com/Huarada/professor-VGC/blob/HEAD/docs/architecture.md).
- **FLAMSA:** [contratos de orquestração e validação de respostas](https://github.com/Huarada/FLAMSA/blob/HEAD/docs/specs/ai-orchestration-contracts.md).
- **Vocal Stress Co-Pilot:** [ADR 002 — dois agentes, com o entrevistador sem acesso às pontuações](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ADR.md#adr-002).

### No Medium

<!-- artigos:start -->
- [How Fixing One Bug Made Me Question My Entire Architecture — Building an AI Agent for Pokémon VGC](https://medium.com/@lucasharada51/how-fixing-one-bug-made-me-question-my-entire-architecture-building-an-ai-agent-for-pok%C3%A9mon-vgc-e98f6bcafec8)
<!-- artigos:end -->

## Atividade técnica

<details>
<summary>Estatísticas públicas, últimas PRs e ADRs</summary>

Estas contagens mostram atividade pública. Os projetos acima trazem o contexto e as evidências do trabalho.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-pt-dark.svg"><img src="assets/stats-pt-light.svg" width="440" alt="Contagens de atividade pública: commits, PRs criadas e mescladas e repositórios ativos."></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/activity-pt-dark.svg"><img src="assets/activity-pt-light.svg" width="100%" alt="Contribuições públicas por semana nos últimos 12 meses."></picture>

### Últimas PRs mescladas

<!-- prs:start -->
- [feat(lookup): code-written answer to "which Pokemon should I replace?" with Smogon quotes (ADR-133)](https://github.com/Huarada/professor-VGC/pull/165)<br><sub>Huarada/professor-VGC, mesclada em 03/12/2026</sub>
- [fix(review): key-play reasons say how sure a knockout was and what it changed; team questions leave the review (ADR-132)](https://github.com/Huarada/professor-VGC/pull/164)<br><sub>Huarada/professor-VGC, mesclada em 03/12/2026</sub>
- [feat(web): React is the product; show warnings and bound evidence there (ADR-131)](https://github.com/Huarada/professor-VGC/pull/163)<br><sub>Huarada/professor-VGC, mesclada em 03/12/2026</sub>
<!-- prs:end -->

### ADRs mais recentes

<!-- notas:start -->
- **professor-VGC**, ADR 133: [A code-written answer to "which Pokemon should I replace?", with Smogon quotes](https://github.com/Huarada/professor-VGC/blob/HEAD/ADR.md#adr-133--a-code-written-answer-to-which-pokemon-should-i-replace-with-smogon-quotes)
- **FLAMSA**, ADR 0190: [Publish and verify finite research attention pulses](https://github.com/Huarada/FLAMSA/blob/HEAD/docs/ADR.md#adr-0190---publish-and-verify-finite-research-attention-pulses)
- **vocal-stress-copilot**, ADR 053: [Pin dependency versions and add a GitHub Actions CI workflow](https://github.com/Huarada/vocal-stress-copilot/blob/HEAD/ADR.md#adr-053--pin-dependency-versions-and-add-a-github-actions-ci-workflow)
<!-- notas:end -->

</details>

## Contato e outros links

[LinkedIn](https://www.linkedin.com/in/eng-lucas-harada) · [Portfólio](https://huarada.github.io/) · [Portfólio Pokémon](https://huarada.github.io/PortfolioPokemon/) · [Kaggle](https://www.kaggle.com/huarada) · [Stack Overflow](https://stackoverflow.com/users/23512309/huarada)

---

<sub>PRs, ADRs, artigos e estatísticas são verificados diariamente por [Python](scripts/build_profile.py) no [GitHub Actions](.github/workflows/update-profile.yml). Banner: [design editável no Figma](https://www.figma.com/design/fNTg8CP0mbK506Impq0FOV), com fonte Barlow Semi Condensed (OFL). [Notas de manutenção](docs/profile-design.md).</sub>

## O que entrego nas PRs

<a href="https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/pr-focus-pt-dark.svg"><img src="assets/pr-focus-pt-light.svg" width="440" alt="Radar dos assuntos das pull requests mescladas: features, corre??es, testes, refatora??o e documenta??o."></picture></a>

Explore as PRs mescladas por assunto:

[Features](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+feat+in%3Atitle&type=pullrequests) ? [Corre??es](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+fix+in%3Atitle&type=pullrequests) ? [Testes](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+test+in%3Atitle&type=pullrequests) ? [Refatora??o](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+refactor+in%3Atitle&type=pullrequests) ? [Docs](https://github.com/search?q=author%3AHuarada+is%3Apr+is%3Amerged+is%3Apublic+docs+in%3Atitle&type=pullrequests)

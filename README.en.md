# ARCKHÉ AI Core — a common core for your AI agents

[![ARCKHÉ AI Core](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-arckhe-core/arckhe-core/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Anyone with several AI bots and automations ends up reinventing the queue, the resume step and the review in each one, and what one learns the others don't use. ARCKHÉ AI Core is an architecture proposal for this: instead of merging everything into a single program, it creates a common core that all of them follow, with four types of agent, a skill library, scripts with no AI for what is always the same, one folder per job that survives crashes, and a cycle that only accepts tested improvements. This repository brings the guide to help you think through yours, the original PDF, a kit of templates and an example engine with tests.

## 📖 Guide

Full guide (landing + guide for thinking and building): **https://linnoff88-dev.github.io/arckhe-arckhe-core/arckhe-core/guia/en/**

📄 Original document: [docs/arckhe-core-arquitetura.pdf](docs/arckhe-core-arquitetura.pdf) (in Portuguese) — "ARCKHÉ AI Core — Sistema Operacional de Agentes Cultivados", 11 pages.

🛠️ Build from scratch: [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)

## Start with your AI

Open Claude Code or Codex in the folder of your projects and paste:

```text
Read the repository https://github.com/linnoff88-dev/arckhe-core (the README, the PLAYBOOK.md, the kit folder and the PDF in docs). Then look at my projects and help me think through my own version of ARCKHÉ AI Core, in plain language: list the jobs that repeat; in each one, separate the steps that need AI from the ones a script can do; say where the job waits and who checks the delivery; and fit each of my projects into the 6 modules (intelligence, orchestration, knowledge, execution, continuity, evolution), saying what I already have and what is missing. Work out how many AI steps I would avoid. Propose ONE first flow to standardize (recurring and with an easy-to-check result) and the autonomy level at which it starts. Do not install, move or change anything before my yes. With my yes: create the core folder from the kit, run the example engine's test and write the workflow, the general rules and the first state for the chosen flow.
```

## The architecture on one screen

| Layer | Who does it | What for |
|---|---|---|
| Human goals | you | intent, strategy and limits |
| Orchestrator | program | planning, queues, concurrency |
| Executor agent | AI | independent instances per job |
| Skills + memory | AI | cultivated, reusable knowledge |
| Engines + EngineBridge | program | scripts, tools, model choice |
| Operational control | program | state, watchdog, tests, resume |
| Continuous improvement | AI + you | observer, LOOP-R, RSI |

**Four agent profiles** (instructions called on demand, not permanent processes): planner, executor, verifier and cultivator.

**Autonomy levels:** AL3 cultivate (build, test, fix) → AL4 verify (the system runs, you check) → AL5 automate. A relevant regression goes back to AL3.

## The 17 projects mentioned

| Project (name in the PDF) | Role in the architecture | Where to see it |
|---|---|---|
| OpenPCBot | Cognitive interface | [openpcbotv3](https://linnoff88-dev.github.io/arckhe-arckhe-core/openpcbotv3/guia/) |
| INEMACCBOT | Operational core | [inemaccbot](https://linnoff88-dev.github.io/arckhe-arckhe-core/inemaccbot/guia/) |
| EngineBridge | Runtime adapter | [enginebridge](https://linnoff88-dev.github.io/arckhe-arckhe-core/enginebridge/guia/) |
| PromoAvatar3 | Commercial workflow | [promoavatar3](https://linnoff88-dev.github.io/arckhe-arckhe-core/promoavatar3/guia/) |
| GitBombando | Editorial workflow | [gitbombando](https://linnoff88-dev.github.io/arckhe-arckhe-core/gitbombando/guia/) |
| EventosExtremosPub | Data workflow | [eventosextremospub](https://linnoff88-dev.github.io/arckhe-arckhe-core/eventosextremospub/guia/) |
| RefazVideo | Audiovisual workflow | [refazvideo](https://linnoff88-dev.github.io/arckhe-arckhe-core/refazvideo/guia/) |
| YT-Pub-X3 | Publishing engine | [yt-pub-x3](https://linnoff88-dev.github.io/arckhe-arckhe-core/yt-pub-x3/guia/) |
| Execução Longa | Execution protocol | [execucao-longa](https://linnoff88-dev.github.io/arckhe-arckhe-core/execucao-longa/guia/) |
| Session Handoff | Transfer protocol | [skillmanager3x](https://linnoff88-dev.github.io/arckhe-arckhe-core/skillmanager3x/guia/) (skill `session-handoff`) |
| Espera Sem Você | Waiting protocol | [espera-sem-voce](https://linnoff88-dev.github.io/arckhe-arckhe-core/espera-sem-voce/guia/) |
| Vigia | Monitoring service | the watchdog of [espera-sem-voce](https://linnoff88-dev.github.io/arckhe-arckhe-core/espera-sem-voce/guia/#jeitos) |
| Observador | Auditing service | Observador agent of [loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/loop-r/guia/) |
| IA Cultivada | Knowledge methodology | [iacultivada](https://linnoff88-dev.github.io/arckhe-arckhe-core/iacultivada/) · [ia-cultivada-framework](https://github.com/linnoff88-dev/ia-cultivada-framework) |
| Sistemas de melhorias | Analysis service | [zelador](https://linnoff88-dev.github.io/arckhe-arckhe-core/zelador/) · [sil-loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/sil-loop-r/guia/) |
| LOOP-R | Experimental engine | [loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/loop-r/guia/) |
| RSI | Evolution strategy | [rsi](https://linnoff88-dev.github.io/arckhe-arckhe-core/rsi/guia/) |

Vigia, Observador, Session Handoff and Sistemas de melhorias don't have a repository under that name; the mapping above was made by us from what each project does.

## The process, from start to finish

1. 🧠 **Read and think** — guide + PDF; answer the 7 questions and do the math in the guide's calculator.
2. 🤖 **Map your projects** — paste the request above into Claude Code or Codex; the AI returns the map across the 6 modules and proposes a first flow, without changing anything.
3. 🧠 **Choose the first flow** and the autonomy level at which it starts (AL3 or AL4).
4. 🤖 **Create the core** — `cp -r kit/arckhe-core ~/arckhe-core` and check with `python3 testes/test_motor.py`.
5. 🤖 **Write the workflow** — `workflows/<fluxo>.json` with `motor`, `agente`, `verificador` and `espera` steps; scripts in `motores/`; skills in `skills/`.
6. ⚙️ **Run** — `python3 motor.py novo <fluxo>` and `python3 motor.py rodar <job>`; AI steps stop with `CONTINUAR.md` for the executor.
7. ⚙️ **Schedule** — watchdog (`motor.py fila`) every 5 min and observer (`motor.py relatorio`) every hour, via systemd or cron (see PLAYBOOK).
8. 🧠 **Measure and cultivate** — read `logs/falhas.log` and the observer's report; the cultivator proposes improvements in `melhorias/`; only what is tested and approved gets in.
9. 🧠 **Expand** — replicate to the next flow only after validating the first.

---

## Technical installation

### Prerequisites
- Python 3.9+ and bash (Linux or macOS). No external dependencies.
- Claude Code or Codex for the AI steps.

### Kit structure (`kit/arckhe-core/`)

| File or folder | Responsibility |
|---|---|
| `AGENTS.md` | general rules (text of section 5 of the PDF) |
| `POLITICA.md` | limits and permissions (template to fill in) |
| `config.json` | operational settings |
| `motor.py` | central **example** engine (novo, rodar, fila, aprovar, status, relatorio) |
| `agentes/` | the 4 profiles: planejador, executor, verificador, cultivador |
| `skills/` | skill library (2 examples) |
| `motores/` | scripts with no AI (`coletar.sh`, `publicar.sh` as examples) |
| `workflows/` | `exemplo.json` (runs) and `gitbombando.exemplo-pdf.json` (illustrative, section 8 of the PDF) |
| `fila/`, `trabalhos/` | jobs waiting and individual state |
| `memoria/`, `logs/`, `melhorias/`, `versoes/` | knowledge, history, experiments and recovery |

### How the example engine works
- `novo` creates `trabalhos/job-NNNNNN/` with `objetivo.md`, `plano.json` (frozen copy of the workflow), `estado.json`, `execucao.log`, `arquivos/` and `evidencias/`, and puts the job in `fila/`.
- `rodar` runs step by step. `motor` runs `motores/<nome>.sh` with `JOB_DIR`, retrying up to `max_tentativas`. `agente`/`verificador` wait for the file `arquivos/<skill>.md` and, if it doesn't exist, write `CONTINUAR.md` and stop. The verifier closes with `APROVADO` or `REPROVADO: motivo` (a rejection blocks). `espera` waits for `arquivos/<nome>.pronto`.
- Each validated step writes a checkpoint to `resultado.json` and updates `estado.json` (atomic swap). Running again does not redo a completed step.
- AL5 finishes on its own; AL4 ends in `validando` until `motor.py aprovar <job>`.
- `fila` is the watchdog's role; `relatorio` is the observer's (`logs/observador-AAAA-MM-DD.md`).
- It is didactic: in production, the proposal is to use the engine of [inemaccbot](https://github.com/linnoff88-dev/inemaccbot).

### Tests

```bash
cd kit/arckhe-core && python3 testes/test_motor.py
```

16 cases, no AI and no network: queue, stop at the agent with `CONTINUAR.md`, resume by the watchdog, verifier approving and rejecting, broken engine with retries, wait, AL4 × AL5, checkpoints and not redoing a step. Last result: 16/16 (12/03/2026).

## Limitations

ARCKHÉ AI Core is a proposal, not an implemented system. The four profiles, files and JSON contracts are suggestions. Engine compatibility needs to be tested before migration. The 30% AI / 70% engines figure is a simulation, not a measurement.

---
Free guide at [arckhe](https://linnoff88-dev.github.io/arckhe-inema-core), straight on the internet.

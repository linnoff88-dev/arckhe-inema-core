# ARCKHÉ AI Core — um núcleo comum para seus agentes de IA

[![ARCKHÉ AI Core](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-arckhe-core/arckhe-core/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Quem tem vários bots e automações de IA acaba reinventando em cada um a fila, a retomada e a revisão, e o que um aprende o outro não usa. O ARCKHÉ AI Core é uma proposta de arquitetura para isso: em vez de juntar tudo num programa só, cria um núcleo comum que todos seguem, com quatro tipos de agente, uma biblioteca de skills, scripts sem IA para o que é sempre igual, uma pasta por trabalho que sobrevive a quedas e um ciclo que só aceita melhoria testada. Este repositório traz o guia para pensar o seu, o PDF original, um kit de modelos e um motor de exemplo com testes.

## 📖 Guia

Guia completo (landing + guia para pensar e construir): **https://linnoff88-dev.github.io/arckhe-arckhe-core/arckhe-core/guia/**

📄 Documento original: [docs/arckhe-core-arquitetura.pdf](docs/arckhe-core-arquitetura.pdf) — "ARCKHÉ AI Core — Sistema Operacional de Agentes Cultivados", 11 páginas.

🛠️ Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Comece pela sua IA

Abra o Claude Code ou o Codex na pasta dos seus projetos e cole:

```text
Leia o repositório https://github.com/linnoff88-dev/arckhe-core (o README, o PLAYBOOK.md, a pasta kit e o PDF em docs). Depois olhe os meus projetos e me ajude a pensar a minha versão do ARCKHÉ AI Core, em linguagem simples: liste os trabalhos que se repetem; em cada um, separe as etapas que precisam de IA das que um script faz; diga onde o trabalho espera e quem confere a entrega; e encaixe cada projeto meu nos 6 módulos (inteligência, orquestração, conhecimento, execução, continuidade, evolução), dizendo o que já tenho e o que falta. Faça a conta de quantas etapas de IA eu evitaria. Proponha UM primeiro fluxo para padronizar (recorrente e com resultado fácil de conferir) e o nível de autonomia em que ele começa. Não instale, não mova e não mude nada antes do meu sim. Com o meu sim: crie a pasta do núcleo a partir do kit, rode o teste do motor de exemplo e escreva o workflow, as regras gerais e o primeiro estado para o fluxo escolhido.
```

## A arquitetura em uma tela

| Camada | Quem faz | Para quê |
|---|---|---|
| Objetivos humanos | você | intenção, estratégia e limites |
| Orquestrador | programa | planejamento, filas, concorrência |
| Agente executor | IA | instâncias independentes por trabalho |
| Skills + memória | IA | conhecimento cultivado e reutilizável |
| Motores + EngineBridge | programa | scripts, ferramentas, escolha do modelo |
| Controle operacional | programa | estado, vigia, testes, retomada |
| Melhoria contínua | IA + você | observador, LOOP-R, RSI |

**Quatro perfis de agente** (instruções chamadas sob demanda, não processos permanentes): planejador, executor, verificador e cultivador.

**Níveis de autonomia:** AL3 cultivar (construir, testar, corrigir) → AL4 verificar (o sistema executa, você confere) → AL5 automatizar. Regressão relevante volta ao AL3.

## Os 17 projetos citados

| Projeto (nome no PDF) | Destino na arquitetura | Onde ver |
|---|---|---|
| OpenPCBot | Interface cognitiva | [openpcbotv3](https://linnoff88-dev.github.io/arckhe-arckhe-core/openpcbotv3/guia/) |
| INEMACCBOT | Núcleo operacional | [inemaccbot](https://linnoff88-dev.github.io/arckhe-arckhe-core/inemaccbot/guia/) |
| EngineBridge | Adaptador de runtimes | [enginebridge](https://linnoff88-dev.github.io/arckhe-arckhe-core/enginebridge/guia/) |
| PromoAvatar3 | Workflow comercial | [promoavatar3](https://linnoff88-dev.github.io/arckhe-arckhe-core/promoavatar3/guia/) |
| GitBombando | Workflow editorial | [gitbombando](https://linnoff88-dev.github.io/arckhe-arckhe-core/gitbombando/guia/) |
| EventosExtremosPub | Workflow de dados | [eventosextremospub](https://linnoff88-dev.github.io/arckhe-arckhe-core/eventosextremospub/guia/) |
| RefazVideo | Workflow audiovisual | [refazvideo](https://linnoff88-dev.github.io/arckhe-arckhe-core/refazvideo/guia/) |
| YT-Pub-X3 | Motor de publicação | [yt-pub-x3](https://linnoff88-dev.github.io/arckhe-arckhe-core/yt-pub-x3/guia/) |
| Execução Longa | Protocolo de execução | [execucao-longa](https://linnoff88-dev.github.io/arckhe-arckhe-core/execucao-longa/guia/) |
| Session Handoff | Protocolo de transferência | [skillmanager3x](https://linnoff88-dev.github.io/arckhe-arckhe-core/skillmanager3x/guia/) (skill `session-handoff`) |
| Espera Sem Você | Protocolo de espera | [espera-sem-voce](https://linnoff88-dev.github.io/arckhe-arckhe-core/espera-sem-voce/guia/) |
| Vigia | Serviço de monitoramento | o vigia do [espera-sem-voce](https://linnoff88-dev.github.io/arckhe-arckhe-core/espera-sem-voce/guia/#jeitos) |
| Observador | Serviço de auditoria | agente Observador do [loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/loop-r/guia/) |
| IA Cultivada | Metodologia de conhecimento | [iacultivada](https://linnoff88-dev.github.io/arckhe-arckhe-core/iacultivada/) · [ia-cultivada-framework](https://github.com/linnoff88-dev/ia-cultivada-framework) |
| Sistemas de melhorias | Serviço de análise | [zelador](https://linnoff88-dev.github.io/arckhe-arckhe-core/zelador/) · [sil-loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/sil-loop-r/guia/) |
| LOOP-R | Motor experimental | [loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/loop-r/guia/) |
| RSI | Estratégia de evolução | [rsi](https://linnoff88-dev.github.io/arckhe-arckhe-core/rsi/guia/) |

Vigia, Observador, Session Handoff e Sistemas de melhorias não têm repositório com esse nome; a correspondência acima foi feita por nós a partir do que cada projeto faz.

## O processo, do início ao fim

1. 🧠 **Ler e pensar** — guia + PDF; responder as 7 perguntas e fazer a conta na calculadora do guia.
2. 🤖 **Mapear os seus projetos** — colar o pedido acima no Claude Code ou no Codex; a IA devolve o mapa nos 6 módulos e propõe um primeiro fluxo, sem mudar nada.
3. 🧠 **Escolher o primeiro fluxo** e o nível de autonomia em que ele começa (AL3 ou AL4).
4. 🤖 **Criar o núcleo** — `cp -r kit/arckhe-core ~/arckhe-core` e conferir com `python3 testes/test_motor.py`.
5. 🤖 **Escrever o workflow** — `workflows/<fluxo>.json` com etapas `motor`, `agente`, `verificador` e `espera`; scripts em `motores/`; skills em `skills/`.
6. ⚙️ **Rodar** — `python3 motor.py novo <fluxo>` e `python3 motor.py rodar <job>`; etapas de IA param com `CONTINUAR.md` para o executor.
7. ⚙️ **Agendar** — vigia (`motor.py fila`) a cada 5 min e observador (`motor.py relatorio`) de hora em hora, por systemd ou cron (ver PLAYBOOK).
8. 🧠 **Medir e cultivar** — ler `logs/falhas.log` e o relatório do observador; o cultivador propõe melhorias em `melhorias/`; só entra o que for testado e aprovado.
9. 🧠 **Expandir** — replicar para o próximo fluxo só depois de validar o primeiro.

---

## Instalação técnica

### Pré-requisitos
- Python 3.9+ e bash (Linux ou macOS). Sem dependências externas.
- Claude Code ou Codex para as etapas de IA.

### Estrutura do kit (`kit/arckhe-core/`)

| Arquivo ou pasta | Responsabilidade |
|---|---|
| `AGENTS.md` | regras gerais (texto da seção 5 do PDF) |
| `POLITICA.md` | limites e permissões (modelo para preencher) |
| `config.json` | configurações operacionais |
| `motor.py` | motor central de **exemplo** (novo, rodar, fila, aprovar, status, relatorio) |
| `agentes/` | os 4 perfis: planejador, executor, verificador, cultivador |
| `skills/` | biblioteca de competências (2 de exemplo) |
| `motores/` | scripts sem IA (`coletar.sh`, `publicar.sh` de exemplo) |
| `workflows/` | `exemplo.json` (roda) e `gitbombando.exemplo-pdf.json` (ilustrativo, seção 8 do PDF) |
| `fila/`, `trabalhos/` | trabalhos aguardando e estado individual |
| `memoria/`, `logs/`, `melhorias/`, `versoes/` | conhecimento, histórico, experimentos e recuperação |

### Como o motor de exemplo funciona
- `novo` cria `trabalhos/job-NNNNNN/` com `objetivo.md`, `plano.json` (cópia congelada do workflow), `estado.json`, `execucao.log`, `arquivos/` e `evidencias/`, e põe o job em `fila/`.
- `rodar` executa etapa por etapa. `motor` roda `motores/<nome>.sh` com `JOB_DIR`, tenta de novo até `max_tentativas`. `agente`/`verificador` esperam o arquivo `arquivos/<skill>.md` e, se não existe, gravam `CONTINUAR.md` e param. O verificador fecha com `APROVADO` ou `REPROVADO: motivo` (reprovação bloqueia). `espera` aguarda `arquivos/<nome>.pronto`.
- Cada etapa validada grava checkpoint em `resultado.json` e atualiza `estado.json` (troca atômica). Rodar de novo não refaz etapa concluída.
- AL5 conclui sozinho; AL4 termina em `validando` até `motor.py aprovar <job>`.
- `fila` é o papel do vigia; `relatorio` é o do observador (`logs/observador-AAAA-MM-DD.md`).
- É didático: em produção, a proposta é usar o motor do [inemaccbot](https://github.com/linnoff88-dev/inemaccbot).

### Testes

```bash
cd kit/arckhe-core && python3 testes/test_motor.py
```

16 casos, sem IA e sem rede: fila, parada no agente com `CONTINUAR.md`, retomada pelo vigia, verificador aprovando e reprovando, motor quebrado com retentativas, espera, AL4 × AL5, checkpoints e não refazer etapa. Último resultado: 16/16 (03/12/2026).

## Limitações

ARCKHÉ AI Core é uma proposta, não um sistema implementado. Os quatro perfis, arquivos e contratos JSON são sugestões. A compatibilidade dos motores precisa ser testada antes da migração. A conta de 30% IA / 70% motores é simulação, não medição.

---
Guia grátis no [arckhe](https://linnoff88-dev.github.io/arckhe-inema-core), direto na internet.

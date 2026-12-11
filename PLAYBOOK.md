# PLAYBOOK — ARCKHÉ AI Core da pasta vazia ao primeiro fluxo rodando

Manual de implementação da proposta [ARCKHÉ AI Core](docs/arckhe-core-arquitetura.pdf). Entender: [guia](https://linnoff88-dev.github.io/arckhe-arckhe-core/arckhe-core/guia/). Kit pronto: [`kit/arckhe-core/`](kit/arckhe-core/).

Quem faz: 🧠 você · ⚙️ script/timer · 🤖 Claude Code/Codex.

## 1. O que você vai construir

Um núcleo comum onde cada trabalho tem uma pasta com estado, um motor que segue a receita (workflow) etapa por etapa, scripts para o que é sempre igual, IA só onde precisa pensar, um verificador antes de entregar, um vigia que retoma o que parou e um observador que junta as falhas para o cultivador propor melhorias.

```mermaid
flowchart TD
  H[Você: objetivo e limites] --> F[fila/]
  F --> M[motor.py rodar]
  M -->|motor| S[motores/*.sh]
  M -->|agente / verificador| C[CONTINUAR.md → Claude Code ou Codex]
  M -->|espera| W[arquivo .pronto]
  S --> K[checkpoint: estado.json + resultado.json]
  C --> K
  W --> K
  K -->|AL4| A[você: motor.py aprovar]
  K -->|AL5| OK[concluído]
  V[vigia: motor.py fila a cada 5 min] --> M
  O[observador: motor.py relatorio] --> L[logs/] --> CU[cultivador → melhorias/] --> P[portão: seu sim] --> SK[skills e motores novos]
```

## 2. Antes de começar

- Linux ou macOS, Python 3.9+, bash. Sem dependências. Testado em Ubuntu (Linux 7.0), Python 3, em 03/12/2026.
- Claude Code ou Codex pela sua assinatura (as etapas de IA). Custo do kit: zero; IA: o que a sua assinatura já cobre.

## 3. A árvore final

```text
arckhe-core/
├── AGENTS.md          regras gerais para todo agente
├── POLITICA.md        o que pode, o que precisa de sim, o que nunca
├── config.json        simultâneos, intervalos, executor padrão
├── motor.py           motor central (exemplo didático)
├── agentes/           planejador.md · executor.md · verificador.md · cultivador.md
├── skills/            uma pasta por competência, com SKILL.md
├── motores/           scripts sem IA, um por etapa "motor"
├── workflows/         uma receita JSON por tipo de trabalho
├── fila/              um arquivo por trabalho pendente
├── trabalhos/         job-NNNNNN/: objetivo.md plano.json estado.json CONTINUAR.md resultado.json evidencias/ arquivos/ execucao.log
├── memoria/           lições acumuladas
├── logs/              falhas.log e relatórios do observador
├── melhorias/         propostas do cultivador (experimentos LOOP-R)
├── versoes/           cópia do que foi trocado, para voltar
└── testes/            test_motor.py
```

## 4. Passos

### Passo 1 — Criar a pasta a partir do kit ⚙️
```bash
git clone https://github.com/linnoff88-dev/arckhe-core.git
cp -r arckhe-core/kit/arckhe-core ~/arckhe-core
cd ~/arckhe-core && python3 testes/test_motor.py   # espera: TUDO OK (16 casos)
```
Do zero, sem o kit: `mkdir -p arckhe-core/{agentes,skills,motores,workflows,fila,trabalhos,memoria,logs,testes,melhorias,versoes}` e escreva os arquivos dos passos seguintes.

### Passo 2 — Regras e limites 🧠
Edite `POLITICA.md` (o que pode sem perguntar, o que exige seu sim, o que nunca). `AGENTS.md` já traz o procedimento de 8 passos e as regras da seção 5 do PDF; acrescente as regras do seu negócio.

### Passo 3 — Mapear seus trabalhos 🤖
Prompt para o Claude Code/Codex, na pasta dos seus projetos:
```text
Leia ~/arckhe-core/AGENTS.md e agentes/planejador.md. Liste os trabalhos que se repetem nos meus projetos. Para cada um, separe as etapas em motor (sempre iguais), agente (precisam pensar), verificador (conferir antes de entregar) e espera (serviço externo). Diga qual é o melhor primeiro fluxo: recorrente e com resultado fácil de conferir. Não crie nada ainda.
```

### Passo 4 — Escrever o workflow 🤖
`workflows/<fluxo>.json` (modelo: `workflows/exemplo.json`):
```json
{
  "nome": "<fluxo>", "autonomia": "AL4", "planejamento": false,
  "max_tentativas": 2, "tempo_maximo_min": 180,
  "etapas": [
    { "tipo": "motor", "nome": "coletar" },
    { "tipo": "agente", "skill": "criar-resumo" },
    { "tipo": "verificador", "skill": "revisar-conteudo" },
    { "tipo": "motor", "nome": "publicar" }
  ]
}
```
Comece em AL3 ou AL4. Cada `motor` precisa de `motores/<nome>.sh` (recebe `JOB_DIR`, sai 0 se deu certo). Cada `agente`/`verificador` precisa de `skills/<skill>/SKILL.md` dizendo que arquivo entregar em `arquivos/<skill>.md`.

### Passo 5 — Rodar um trabalho ⚙️ + 🤖
```bash
python3 motor.py novo <fluxo> "objetivo em uma frase"   # imprime job-000001
python3 motor.py rodar job-000001                        # roda até precisar de IA
cat trabalhos/job-000001/CONTINUAR.md                    # o que a IA deve fazer
```
Prompt para o executor:
```text
Leia ~/arckhe-core/AGENTS.md, agentes/executor.md e trabalhos/job-000001/CONTINUAR.md. Faça só a etapa pedida, grave o arquivo indicado e rode python3 motor.py rodar job-000001. Não refaça etapas concluídas.
```
No fim: AL4 → confira `arquivos/` e rode `python3 motor.py aprovar job-000001`.

### Passo 6 — Agendar o vigia e o observador ⚙️
Systemd do usuário (`~/.config/systemd/user/`):
```ini
# arckhe-core-vigia.service
[Service]
Type=oneshot
WorkingDirectory=%h/arckhe-core
ExecStart=/usr/bin/python3 motor.py fila
```
```ini
# arckhe-core-vigia.timer
[Timer]
OnCalendar=*:0/5
Persistent=true
[Install]
WantedBy=timers.target
```
Faça o mesmo par `arckhe-core-observador` com `motor.py relatorio` e `OnCalendar=hourly`. Ative: `systemctl --user daemon-reload && systemctl --user enable --now arckhe-core-vigia.timer arckhe-core-observador.timer`.
Cron equivalente: `*/5 * * * * cd ~/arckhe-core && python3 motor.py fila` e `0 * * * * cd ~/arckhe-core && python3 motor.py relatorio`.

Agenda da proposta (seção 14): motor sob demanda · vigia 5 min (sem IA) · observador 1 h (geralmente sem IA) · consolidação de falhas diária · cultivador semanal (com IA) · LOOP-R sob demanda · meta-RSI mensal (opcional).

### Passo 7 — Cultivar 🤖 + 🧠
Prompt semanal:
```text
Leia ~/arckhe-core/agentes/cultivador.md, logs/falhas.log e os relatórios logs/observador-*.md da semana. Agrupe as falhas por causa e proponha no máximo 3 mudanças pequenas em melhorias/, cada uma com evidência, como testar e como desfazer. Não altere skills, motores nem workflows.
```
Você aprova; antes de trocar, copie o arquivo antigo para `versoes/`. Para experimentos com comparação, use o [LOOP-R](https://github.com/linnoff88-dev/loop-r).

### Passo 8 — Subir a autonomia e expandir 🧠
Depois de uma série de execuções aprovadas sem correção, mude `autonomia` para AL5. Uma regressão relevante devolve o fluxo para AL3. Só então leve o padrão ao próximo fluxo.

## 5. Testes

```bash
python3 testes/test_motor.py
```
16 casos: criar e enfileirar; parar no agente com CONTINUAR.md; retomar pelo vigia; verificador aprovando e reprovando (bloqueia e registra); motor quebrado com 2 retentativas e falha com motivo; espera; AL4 exige aprovação; AL5 conclui só; checkpoints; não refazer etapa; relatório do observador.

## 6. Ir para produção na ARCKHÉ AI

O `motor.py` daqui é didático. A proposta é aproveitar o motor do [inemaccbot](https://github.com/linnoff88-dev/inemaccbot) como núcleo operacional, o [EngineBridge](https://github.com/linnoff88-dev/enginebridge) para escolher o executor por etapa, o vigia do [espera-sem-voce](https://github.com/linnoff88-dev/espera-sem-voce) e a [execução longa](https://github.com/linnoff88-dev/execucao-longa) para continuidade. Comece pelo GitBombando (seção 18 do PDF) e teste a compatibilidade de cada motor antes de migrar.

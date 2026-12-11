# ARCKHÉ AI Core — un núcleo común para tus agentes de IA

[![ARCKHÉ AI Core](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-arckhe-core/arckhe-core/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quien tiene varios bots y automatizaciones de IA termina reinventando en cada uno la cola, la reanudación y la revisión, y lo que uno aprende el otro no lo usa. ARCKHÉ AI Core es una propuesta de arquitectura para esto: en vez de juntar todo en un solo programa, crea un núcleo común que todos siguen, con cuatro tipos de agente, una biblioteca de skills, scripts sin IA para lo que siempre es igual, una carpeta por trabajo que sobrevive a las caídas y un ciclo que solo acepta mejoras probadas. Este repositorio trae la guía para pensar el tuyo, el PDF original, un kit de modelos y un motor de ejemplo con pruebas.

## 📖 Guía

Guía completa (landing + guía para pensar y construir): **https://linnoff88-dev.github.io/arckhe-arckhe-core/arckhe-core/guia/es/**

📄 Documento original: [docs/arckhe-core-arquitetura.pdf](docs/arckhe-core-arquitetura.pdf) (en portugués) — "ARCKHÉ AI Core — Sistema Operacional de Agentes Cultivados", 11 páginas.

🛠️ Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md) (en portugués)

## Empieza por tu IA

Abre Claude Code o Codex en la carpeta de tus proyectos y pega:

```text
Lee el repositorio https://github.com/linnoff88-dev/arckhe-core (el README, el PLAYBOOK.md, la carpeta kit y el PDF en docs). Después mira mis proyectos y ayúdame a pensar mi versión de ARCKHÉ AI Core, en lenguaje simple: lista los trabajos que se repiten; en cada uno, separa las etapas que necesitan IA de las que hace un script; dime dónde espera el trabajo y quién revisa la entrega; y encaja cada proyecto mío en los 6 módulos (inteligencia, orquestación, conocimiento, ejecución, continuidad, evolución), diciendo qué ya tengo y qué falta. Haz la cuenta de cuántas etapas de IA evitaría. Propón UN primer flujo para estandarizar (recurrente y con resultado fácil de revisar) y el nivel de autonomía con el que empieza. No instales, no muevas ni cambies nada antes de mi sí. Con mi sí: crea la carpeta del núcleo a partir del kit, ejecuta la prueba del motor de ejemplo y escribe el workflow, las reglas generales y el primer estado para el flujo elegido.
```

## La arquitectura en una pantalla

| Capa | Quién lo hace | Para qué |
|---|---|---|
| Objetivos humanos | tú | intención, estrategia y límites |
| Orquestador | programa | planificación, colas, concurrencia |
| Agente ejecutor | IA | instancias independientes por trabajo |
| Skills + memoria | IA | conocimiento cultivado y reutilizable |
| Motores + EngineBridge | programa | scripts, herramientas, elección del modelo |
| Control operativo | programa | estado, vigía, pruebas, reanudación |
| Mejora continua | IA + tú | observador, LOOP-R, RSI |

**Cuatro perfiles de agente** (instrucciones que se llaman bajo demanda, no procesos permanentes): planificador, ejecutor, verificador y cultivador.

**Niveles de autonomía:** AL3 cultivar (construir, probar, corregir) → AL4 verificar (el sistema ejecuta, tú revisas) → AL5 automatizar. Una regresión relevante vuelve a AL3.

## Los 17 proyectos citados

| Proyecto (nombre en el PDF) | Destino en la arquitectura | Dónde verlo |
|---|---|---|
| OpenPCBot | Interfaz cognitiva | [openpcbotv3](https://linnoff88-dev.github.io/arckhe-arckhe-core/openpcbotv3/guia/) |
| INEMACCBOT | Núcleo operativo | [inemaccbot](https://linnoff88-dev.github.io/arckhe-arckhe-core/inemaccbot/guia/) |
| EngineBridge | Adaptador de runtimes | [enginebridge](https://linnoff88-dev.github.io/arckhe-arckhe-core/enginebridge/guia/) |
| PromoAvatar3 | Workflow comercial | [promoavatar3](https://linnoff88-dev.github.io/arckhe-arckhe-core/promoavatar3/guia/) |
| GitBombando | Workflow editorial | [gitbombando](https://linnoff88-dev.github.io/arckhe-arckhe-core/gitbombando/guia/) |
| EventosExtremosPub | Workflow de datos | [eventosextremospub](https://linnoff88-dev.github.io/arckhe-arckhe-core/eventosextremospub/guia/) |
| RefazVideo | Workflow audiovisual | [refazvideo](https://linnoff88-dev.github.io/arckhe-arckhe-core/refazvideo/guia/) |
| YT-Pub-X3 | Motor de publicación | [yt-pub-x3](https://linnoff88-dev.github.io/arckhe-arckhe-core/yt-pub-x3/guia/) |
| Execução Longa | Protocolo de ejecución | [execucao-longa](https://linnoff88-dev.github.io/arckhe-arckhe-core/execucao-longa/guia/) |
| Session Handoff | Protocolo de transferencia | [skillmanager3x](https://linnoff88-dev.github.io/arckhe-arckhe-core/skillmanager3x/guia/) (skill `session-handoff`) |
| Espera Sem Você | Protocolo de espera | [espera-sem-voce](https://linnoff88-dev.github.io/arckhe-arckhe-core/espera-sem-voce/guia/) |
| Vigia | Servicio de monitoreo | el vigía de [espera-sem-voce](https://linnoff88-dev.github.io/arckhe-arckhe-core/espera-sem-voce/guia/#jeitos) |
| Observador | Servicio de auditoría | agente Observador de [loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/loop-r/guia/) |
| IA Cultivada | Metodología de conocimiento | [iacultivada](https://linnoff88-dev.github.io/arckhe-arckhe-core/iacultivada/) · [ia-cultivada-framework](https://github.com/linnoff88-dev/ia-cultivada-framework) |
| Sistemas de melhorias | Servicio de análisis | [zelador](https://linnoff88-dev.github.io/arckhe-arckhe-core/zelador/) · [sil-loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/sil-loop-r/guia/) |
| LOOP-R | Motor experimental | [loop-r](https://linnoff88-dev.github.io/arckhe-arckhe-core/loop-r/guia/) |
| RSI | Estrategia de evolución | [rsi](https://linnoff88-dev.github.io/arckhe-arckhe-core/rsi/guia/) |

Vigia, Observador, Session Handoff y Sistemas de melhorias no tienen un repositorio con ese nombre; la correspondencia de arriba la hicimos nosotros a partir de lo que hace cada proyecto.

## El proceso, de principio a fin

1. 🧠 **Leer y pensar** — guía + PDF; responder las 7 preguntas y hacer la cuenta en la calculadora de la guía.
2. 🤖 **Mapear tus proyectos** — pegar el pedido de arriba en Claude Code o Codex; la IA devuelve el mapa en los 6 módulos y propone un primer flujo, sin cambiar nada.
3. 🧠 **Elegir el primer flujo** y el nivel de autonomía con el que empieza (AL3 o AL4).
4. 🤖 **Crear el núcleo** — `cp -r kit/arckhe-core ~/arckhe-core` y verificar con `python3 testes/test_motor.py`.
5. 🤖 **Escribir el workflow** — `workflows/<fluxo>.json` con etapas `motor`, `agente`, `verificador` y `espera`; scripts en `motores/`; skills en `skills/`.
6. ⚙️ **Ejecutar** — `python3 motor.py novo <fluxo>` y `python3 motor.py rodar <job>`; las etapas de IA se detienen con `CONTINUAR.md` para el ejecutor.
7. ⚙️ **Programar** — vigía (`motor.py fila`) cada 5 min y observador (`motor.py relatorio`) cada hora, por systemd o cron (ver PLAYBOOK).
8. 🧠 **Medir y cultivar** — leer `logs/falhas.log` y el informe del observador; el cultivador propone mejoras en `melhorias/`; solo entra lo que esté probado y aprobado.
9. 🧠 **Expandir** — replicar al siguiente flujo solo después de validar el primero.

---

## Instalación técnica

### Requisitos previos
- Python 3.9+ y bash (Linux o macOS). Sin dependencias externas.
- Claude Code o Codex para las etapas de IA.

### Estructura del kit (`kit/arckhe-core/`)

| Archivo o carpeta | Responsabilidad |
|---|---|
| `AGENTS.md` | reglas generales (texto de la sección 5 del PDF) |
| `POLITICA.md` | límites y permisos (modelo para completar) |
| `config.json` | configuraciones operativas |
| `motor.py` | motor central de **ejemplo** (novo, rodar, fila, aprovar, status, relatorio) |
| `agentes/` | los 4 perfiles: planejador, executor, verificador, cultivador |
| `skills/` | biblioteca de competencias (2 de ejemplo) |
| `motores/` | scripts sin IA (`coletar.sh`, `publicar.sh` de ejemplo) |
| `workflows/` | `exemplo.json` (se ejecuta) y `gitbombando.exemplo-pdf.json` (ilustrativo, sección 8 del PDF) |
| `fila/`, `trabalhos/` | trabajos en espera y estado individual |
| `memoria/`, `logs/`, `melhorias/`, `versoes/` | conocimiento, historial, experimentos y recuperación |

### Cómo funciona el motor de ejemplo
- `novo` crea `trabalhos/job-NNNNNN/` con `objetivo.md`, `plano.json` (copia congelada del workflow), `estado.json`, `execucao.log`, `arquivos/` y `evidencias/`, y pone el job en `fila/`.
- `rodar` ejecuta etapa por etapa. `motor` ejecuta `motores/<nome>.sh` con `JOB_DIR` y reintenta hasta `max_tentativas`. `agente`/`verificador` esperan el archivo `arquivos/<skill>.md` y, si no existe, graban `CONTINUAR.md` y se detienen. El verificador cierra con `APROVADO` o `REPROVADO: motivo` (la reprobación bloquea). `espera` aguarda `arquivos/<nome>.pronto`.
- Cada etapa validada graba un checkpoint en `resultado.json` y actualiza `estado.json` (intercambio atómico). Ejecutar de nuevo no rehace la etapa concluida.
- AL5 concluye solo; AL4 termina en `validando` hasta `motor.py aprovar <job>`.
- `fila` es el papel del vigía; `relatorio` es el del observador (`logs/observador-AAAA-MM-DD.md`).
- Es didáctico: en producción, la propuesta es usar el motor de [inemaccbot](https://github.com/linnoff88-dev/inemaccbot).

### Pruebas

```bash
cd kit/arckhe-core && python3 testes/test_motor.py
```

16 casos, sin IA y sin red: cola, parada en el agente con `CONTINUAR.md`, reanudación por el vigía, verificador aprobando y reprobando, motor roto con reintentos, espera, AL4 × AL5, checkpoints y no rehacer etapa. Último resultado: 16/16 (03/12/2026).

## Limitaciones

ARCKHÉ AI Core es una propuesta, no un sistema implementado. Los cuatro perfiles, archivos y contratos JSON son sugerencias. La compatibilidad de los motores debe probarse antes de la migración. La cuenta de 30% IA / 70% motores es una simulación, no una medición.

---
Guía gratis en [arckhe](https://linnoff88-dev.github.io/arckhe-inema-core), directo en internet.

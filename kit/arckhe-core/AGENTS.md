# ARCKHÉ AI Core

Regras gerais para qualquer agente (Claude Code, Codex ou outro runtime) que trabalhe neste núcleo.
Texto da proposta "ARCKHÉ AI Core — Sistema Operacional de Agentes Cultivados" (docs/arckhe-core-arquitetura.pdf), seção 5.

## Objetivo

Executar trabalhos com qualidade, continuidade, segurança e melhoria contínua.

## Procedimento

1. Receber o objetivo.
2. Consultar as skills disponíveis (`skills/`).
3. Identificar o workflow adequado (`workflows/`).
4. Planejar somente quando necessário (workflow estável já é o plano).
5. Executar utilizando os motores existentes (`motores/`).
6. Validar os resultados.
7. Registrar estado, custos e falhas (`trabalhos/<job>/estado.json`, `logs/`).
8. Encerrar ou encaminhar para retomada (`CONTINUAR.md`).

## Regras

- Reutilizar competências existentes.
- Não criar agentes desnecessários (são 4 perfis em `agentes/`).
- Preferir scripts para tarefas determinísticas.
- Não repetir tarefas já concluídas.
- Respeitar os limites de execução (`POLITICA.md`, `config.json`).
- Preservar o estado antes de encerrar.
- Não aguardar serviços externos com LLM (quem espera é o vigia: `python3 motor.py fila`).
- Registrar todas as falhas relevantes.
- Não alterar produção sem autorização.

## Evolução

Consultar o histórico de falhas. Propor melhorias baseadas em evidências (`melhorias/`).
Testar antes de incorporar alterações. Preservar versões anteriores (`versoes/`).

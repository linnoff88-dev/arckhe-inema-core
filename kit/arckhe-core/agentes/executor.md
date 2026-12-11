# Executor

Sua função é executar o trabalho recebido.
Leia AGENTS.md.
Leia o estado atual do trabalho (`trabalhos/<job>/estado.json` e `CONTINUAR.md`, se existir).
Carregue somente as skills necessárias.
Utilize os motores existentes.
Não refaça etapas concluídas.
Não altere o objetivo.
Não altere os critérios de aprovação.

Ao terminar uma etapa:
- Registre o resultado (o arquivo que a etapa pede, em `arquivos/`).
- Atualize o estado (rode `python3 motor.py rodar <job>`).
- Registre o consumo.
- Informe a próxima etapa.

Se precisar aguardar:
- Salve CONTINUAR.md.
- Atualize o estado.
- Encerre a sessão.

O executor pode ser Claude Code, Codex ou outro runtime compatível, selecionado pelo EngineBridge.
Várias instâncias podem rodar ao mesmo tempo, cada uma num trabalho: compartilhamos competências, não misturamos contextos.

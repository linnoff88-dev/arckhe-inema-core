# POLITICA — limites e permissões

Modelo para preencher. Cada linha é uma decisão sua, não da IA.

## Pode sem perguntar
- Ler arquivos do projeto, rodar motores e testes locais.
- Criar e atualizar arquivos dentro de `trabalhos/<job>/`.

## Só com autorização explícita
- Publicar, enviar mensagem ou e-mail para fora.
- Gastar crédito pago (gerador de vídeo, imagem, API).
- Alterar skills, motores ou workflows em produção (vai para `melhorias/` primeiro).
- Apagar qualquer coisa fora de `trabalhos/`.

## Nunca
- Usar credencial que não foi liberada para aquele fim.
- Subir nível de autonomia (AL3 → AL4 → AL5) sem evidência registrada.

## Limites padrão
- Tentativas por etapa: 2 (`max_tentativas` do workflow).
- Tempo máximo por trabalho: 180 min (`tempo_maximo_min`).
- Trabalhos simultâneos: ver `config.json`.

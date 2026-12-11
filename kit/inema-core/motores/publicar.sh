#!/usr/bin/env bash
# Motor de exemplo (sem IA): "publica" copiando o resumo aprovado para arquivos/publicado.md.
# Troque pelo seu publicador real (o yt-pub-x3 faz isso na ARCKHÉ AI).
set -euo pipefail
: "${JOB_DIR:?}"
test -s "$JOB_DIR/arquivos/criar-resumo.md"
cp "$JOB_DIR/arquivos/criar-resumo.md" "$JOB_DIR/arquivos/publicado.md"

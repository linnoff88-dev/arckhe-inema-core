#!/usr/bin/env bash
# Motor de exemplo (sem IA): junta os dados do dia em arquivos/dados.txt.
# Troque pelo seu coletor real (planilha, API pública, pasta de pedidos...).
set -euo pipefail
: "${JOB_DIR:?}"
{
  echo "data: $(date +%F)"
  echo "arquivos no projeto: $(ls -1 "$JOB_DIR/.." | wc -l) trabalhos registrados"
} > "$JOB_DIR/arquivos/dados.txt"

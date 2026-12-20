#!/usr/bin/env bash
# Degrau AL5: roda a tarefa (AL3) e o conferidor (AL4) sem você. Passou → silêncio. Falhou → ALERTA.txt.
# Uso: bash escada-terminal/al5-rotina.sh [tarefas.csv]   (padrão: exemplo/tarefas.csv)
set -uo pipefail
KIT="$(cd "$(dirname "$0")/.." && pwd)"
CSV="${1:-$KIT/exemplo/tarefas.csv}"
cd "$KIT" || exit 2
rm -f ALERTA.txt
if ! python3 -m kit raiox "$CSV" > relatorio.md 2> rotina-erro.txt; then
  { echo "ALERTA $(date '+%F %T'): o raio-x não rodou"; cat rotina-erro.txt; } > ALERTA.txt
  echo "falhou: veja ALERTA.txt"; exit 1
fi
if ! python3 -m kit conferir relatorio.md > rotina-conferencia.txt; then
  { echo "ALERTA $(date '+%F %T'): o relatório não passou na conferência"; cat rotina-conferencia.txt; } > ALERTA.txt
  echo "falhou: veja ALERTA.txt"; exit 1
fi
rm -f rotina-erro.txt
echo "ok $(date '+%F %T'): relatorio.md gerado e conferido; ninguém precisou ser chamado"

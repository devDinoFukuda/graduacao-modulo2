#!/usr/bin/env bash
set -euo pipefail

VENV_PATH=${1:-.venv}
FORCE=${FORCE:-0}

echo "=== Configurando ambiente Python 3.12 no Linux ==="

if ! command -v python3.12 >/dev/null 2>&1; then
  echo "Python 3.12 não encontrado. Instale-o e execute novamente." >&2
  exit 1
fi

if [ -d "$VENV_PATH" ] && [ "$FORCE" -eq 1 ]; then
  echo "Removendo ambiente virtual existente em $VENV_PATH"
  rm -rf "$VENV_PATH"
fi

python3.12 -m venv "$VENV_PATH"

source "$VENV_PATH/bin/activate"

python -m ensurepip --upgrade
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .

echo "Ambiente configurado com sucesso. Execute:" 
cat <<EOF

source $VENV_PATH/bin/activate
coverage run --branch -m unittest discover -s tests
coverage report -m
python -m industrial_automation.cli.app
EOF

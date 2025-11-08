#!/usr/bin/env bash
set -euo pipefail

VENV_PATH=${1:-.venv}
FORCE=${FORCE:-0}

printf '=== Configurando ambiente Python 3.12 no macOS ===
'

if ! command -v python3.12 >/dev/null 2>&1; then
  printf 'Python 3.12 não encontrado. Instale via Homebrew (brew install python@3.12) e tente novamente.
' >&2
  exit 1
fi

if [ -d "$VENV_PATH" ] && [ "$FORCE" -eq 1 ]; then
  printf 'Removendo ambiente virtual existente em %s
' "$VENV_PATH"
  rm -rf "$VENV_PATH"
fi

python3.12 -m venv "$VENV_PATH"

# shellcheck disable=SC1090
source "$VENV_PATH/bin/activate"

python -m ensurepip --upgrade
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .

printf 'Ambiente configurado com sucesso. Execute:

source %s/bin/activate
coverage run --branch -m unittest discover -s tests
coverage report -m
python -m industrial_automation.cli.app
' "$VENV_PATH"

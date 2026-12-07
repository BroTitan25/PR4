#!/usr/bin/env bash
# Запуск: ./run.sh asm|vm|test [аргументы]
set -e
cd "$(dirname "$0")"
PYTHON="${PYTHON:-$(command -v python || command -v python3)}"
export PYTHONPATH="src${PYTHONPATH:+:$PYTHONPATH}"

case "$1" in
  asm)  shift; exec "$PYTHON" -m uvm.assembler "$@" ;;
  vm)   shift; exec "$PYTHON" -m uvm.interpreter "$@" ;;
  test) exec "$PYTHON" -m unittest discover -s tests -t . -v ;;
  *)    echo "Использование: $0 asm|vm|test [аргументы]" >&2; exit 2 ;;
esac

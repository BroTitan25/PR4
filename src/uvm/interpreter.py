"""CLI-приложение интерпретатора УВМ."""

import argparse
import sys

from uvm.errors import UvmError
from uvm.machine import Machine

EXIT_OK = 0
EXIT_FAILURE = 1


def build_arg_parser():
    """Создаёт разбор аргументов командной строки."""
    parser = argparse.ArgumentParser(
        prog="interpreter",
        description="Интерпретатор учебной виртуальной машины (УВМ).",
    )
    parser.add_argument("program", help="двоичный файл с программой")
    parser.add_argument("dump", help="CSV-файл для дампа памяти")
    parser.add_argument(
        "--range",
        nargs=2,
        type=int,
        required=True,
        metavar=("START", "END"),
        help="диапазон адресов дампа: START включительно, END исключая",
    )
    return parser


def execute(program_path, dump_path, start, end):
    """Выполняет программу и сохраняет дамп памяти."""
    with open(program_path, "rb") as source:
        machine = Machine(source.read())
    machine.run()
    machine.dump_csv(dump_path, start, end)


def main(argv=None):
    """Точка входа: выполняет программу, возвращает код выхода."""
    args = build_arg_parser().parse_args(argv)
    start, end = args.range
    try:
        execute(args.program, args.dump, start, end)
    except (OSError, UvmError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return EXIT_FAILURE
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())

"""CLI-приложение ассемблера УВМ."""

import argparse
import sys

from uvm.errors import UvmError
from uvm.parser import load_program

EXIT_OK = 0
EXIT_FAILURE = 1


def build_arg_parser():
    """Создаёт разбор аргументов командной строки."""
    parser = argparse.ArgumentParser(
        prog="assembler",
        description="Ассемблер учебной виртуальной машины (УВМ).",
    )
    parser.add_argument("source", help="путь к исходному файлу (YAML)")
    parser.add_argument("output", help="путь к двоичному файлу-результату")
    parser.add_argument(
        "--test",
        action="store_true",
        help="режим тестирования: вывод результата на экран",
    )
    return parser


def format_fields(instruction):
    """Форматирует поля команды как в тестах спецификации."""
    return f"A={instruction.a}, B={instruction.b}"


def main(argv=None):
    """Точка входа: ассемблирует программу, возвращает код выхода."""
    args = build_arg_parser().parse_args(argv)
    try:
        program = load_program(args.source)
    except (OSError, UvmError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return EXIT_FAILURE
    if args.test:
        for instruction in program:
            print(format_fields(instruction))
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())

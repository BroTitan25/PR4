"""CLI-приложение ассемблера УВМ."""

import argparse
import os
import sys

from uvm.encoder import encode, encode_program, format_bytes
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


def write_binary(path, data):
    """Записывает машинный код в двоичный файл."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as target:
        target.write(data)


def main(argv=None):
    """Точка входа: ассемблирует программу, возвращает код выхода."""
    args = build_arg_parser().parse_args(argv)
    try:
        program = load_program(args.source)
        write_binary(args.output, encode_program(program))
    except (OSError, UvmError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return EXIT_FAILURE
    print(f"Ассемблировано команд: {len(program)}")
    if args.test:
        for instruction in program:
            print(format_bytes(encode(instruction)))
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())

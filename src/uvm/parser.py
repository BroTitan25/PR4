"""Разбор исходного текста на языке ассемблера (YAML)."""

import yaml

from uvm.errors import AssemblerError
from uvm.isa import MNEMONICS, Instruction, max_operand

MIN_OPERAND = 0
COMMAND_KEYS = 1


def parse_source(text):
    """Преобразует YAML-текст программы в список команд."""
    try:
        document = yaml.safe_load(text)
    except yaml.YAMLError as error:
        raise AssemblerError(f"некорректный YAML: {error}") from error
    if not isinstance(document, list):
        raise AssemblerError("программа должна быть списком команд")
    return [
        parse_command(item, number)
        for number, item in enumerate(document, start=1)
    ]


def parse_command(item, number):
    """Преобразует один элемент списка в команду."""
    if not isinstance(item, dict) or len(item) != COMMAND_KEYS:
        raise AssemblerError(
            f"команда {number}: ожидается пара «мнемоника: операнд»"
        )
    (name, operand), = item.items()
    if name not in MNEMONICS:
        raise AssemblerError(f"команда {number}: неизвестная мнемоника {name}")
    opcode = MNEMONICS[name]
    check_operand(operand, opcode, number)
    return Instruction(a=opcode, b=operand)


def check_operand(operand, opcode, number):
    """Проверяет, что операнд — целое число допустимого диапазона."""
    if isinstance(operand, bool) or not isinstance(operand, int):
        raise AssemblerError(f"команда {number}: операнд должен быть целым")
    limit = max_operand(opcode)
    if operand < MIN_OPERAND or operand > limit:
        raise AssemblerError(
            f"команда {number}: операнд {operand} "
            f"вне диапазона {MIN_OPERAND}..{limit}"
        )


def load_program(path):
    """Читает файл с программой и возвращает список команд."""
    with open(path, encoding="utf-8") as source:
        return parse_source(source.read())

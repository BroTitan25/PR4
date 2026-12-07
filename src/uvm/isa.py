"""Спецификация системы команд УВМ."""

from dataclasses import dataclass

COMMAND_SIZE = 3
BYTE_BITS = 8
BYTE_MASK = (1 << BYTE_BITS) - 1
OPCODE_BITS = 4
OPCODE_MASK = (1 << OPCODE_BITS) - 1

LOAD_CONST = 9
READ_MEM = 7
WRITE_MEM = 14
POPCNT = 11

WIDE_FIELD_BITS = 17
NARROW_FIELD_BITS = 14

MNEMONICS = {
    "load_const": LOAD_CONST,
    "read_mem": READ_MEM,
    "write_mem": WRITE_MEM,
    "popcnt": POPCNT,
}

NAMES = {opcode: name for name, opcode in MNEMONICS.items()}

FIELD_BITS = {
    LOAD_CONST: WIDE_FIELD_BITS,
    READ_MEM: WIDE_FIELD_BITS,
    WRITE_MEM: NARROW_FIELD_BITS,
    POPCNT: NARROW_FIELD_BITS,
}


@dataclass(frozen=True)
class Instruction:
    """Команда в промежуточном представлении: поля A и B."""

    a: int
    b: int


def max_operand(opcode):
    """Возвращает максимальное значение поля B для команды."""
    return (1 << FIELD_BITS[opcode]) - 1

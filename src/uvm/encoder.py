"""Преобразование команд в машинный код и обратно."""

from uvm.errors import MachineError
from uvm.isa import (
    COMMAND_SIZE,
    FIELD_BITS,
    OPCODE_BITS,
    OPCODE_MASK,
    Instruction,
)

BYTE_ORDER = "little"


def encode(instruction):
    """Кодирует команду в COMMAND_SIZE байт (младший байт первым)."""
    word = instruction.a | (instruction.b << OPCODE_BITS)
    return word.to_bytes(COMMAND_SIZE, BYTE_ORDER)


def encode_program(program):
    """Кодирует список команд в последовательность байт."""
    return b"".join(encode(instruction) for instruction in program)


def decode(raw):
    """Декодирует COMMAND_SIZE байт в команду."""
    if len(raw) != COMMAND_SIZE:
        raise MachineError("неполная команда")
    word = int.from_bytes(raw, BYTE_ORDER)
    opcode = word & OPCODE_MASK
    if opcode not in FIELD_BITS:
        raise MachineError(f"неизвестный код операции {opcode}")
    operand = (word >> OPCODE_BITS) & ((1 << FIELD_BITS[opcode]) - 1)
    return Instruction(a=opcode, b=operand)


def format_bytes(raw):
    """Форматирует байты как в тестах спецификации: 0xD9, 0x2B, 0x00."""
    return ", ".join(f"0x{byte:02X}" for byte in raw)

"""Тесты машинного кода: байтовые последовательности из спецификации."""

import os
import tempfile
import unittest

from uvm.assembler import main
from uvm.encoder import decode, encode, encode_program, format_bytes
from uvm.errors import MachineError
from uvm.isa import Instruction

SPEC_BYTES = [
    (Instruction(a=9, b=701), bytes([0xD9, 0x2B, 0x00])),
    (Instruction(a=7, b=595), bytes([0x37, 0x25, 0x00])),
    (Instruction(a=14, b=758), bytes([0x6E, 0x2F, 0x00])),
    (Instruction(a=11, b=736), bytes([0x0B, 0x2E, 0x00])),
]

EXAMPLE = os.path.join(
    os.path.dirname(__file__), "..", "examples", "spec_tests.yaml"
)


class EncodeTest(unittest.TestCase):
    """Кодирование и декодирование команд."""

    def test_spec_bytes(self):
        """Байты совпадают с тестами спецификации."""
        for instruction, expected in SPEC_BYTES:
            self.assertEqual(encode(instruction), expected)

    def test_decode_roundtrip(self):
        """Декодирование обратно даёт исходную команду."""
        for instruction, raw in SPEC_BYTES:
            self.assertEqual(decode(raw), instruction)

    def test_decode_unknown_opcode(self):
        """Неизвестный код операции."""
        with self.assertRaises(MachineError):
            decode(bytes([0x01, 0x00, 0x00]))

    def test_format_bytes(self):
        """Формат вывода байт."""
        self.assertEqual(format_bytes(bytes([0xD9, 0x2B, 0x00])),
                         "0xD9, 0x2B, 0x00")


class AssemblerCliTest(unittest.TestCase):
    """Ассемблирование файла со всеми командами спецификации."""

    def test_example_file(self):
        """Файл examples/spec_tests.yaml даёт все байты из спецификации."""
        expected = encode_program([item[0] for item in SPEC_BYTES])
        with tempfile.TemporaryDirectory() as folder:
            output = os.path.join(folder, "out.bin")
            self.assertEqual(main([EXAMPLE, output, "--test"]), 0)
            with open(output, "rb") as result:
                self.assertEqual(result.read(), expected)

    def test_missing_file(self):
        """Отсутствующий исходный файл — код выхода 1."""
        self.assertEqual(main(["no_such.yaml", "out.bin"]), 1)


if __name__ == "__main__":
    unittest.main()

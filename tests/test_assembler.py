"""Тесты ассемблера: промежуточное представление из спецификации УВМ."""

import unittest

from uvm.errors import AssemblerError
from uvm.isa import Instruction
from uvm.parser import parse_source

SPEC_SOURCE = """
- load_const: 701
- read_mem: 595
- write_mem: 758
- popcnt: 736
"""

SPEC_FIELDS = [
    Instruction(a=9, b=701),
    Instruction(a=7, b=595),
    Instruction(a=14, b=758),
    Instruction(a=11, b=736),
]


class SpecFieldsTest(unittest.TestCase):
    """Поля A и B совпадают с тестами спецификации."""

    def test_all_spec_commands(self):
        """Все четыре команды из спецификации."""
        self.assertEqual(parse_source(SPEC_SOURCE), SPEC_FIELDS)

    def test_each_command_separately(self):
        """Каждая команда транслируется независимо."""
        for name, expected in zip(
            ("load_const: 701", "read_mem: 595",
             "write_mem: 758", "popcnt: 736"),
            SPEC_FIELDS,
        ):
            self.assertEqual(parse_source(f"- {name}"), [expected])


class ErrorsTest(unittest.TestCase):
    """Некорректные программы отклоняются."""

    def test_unknown_mnemonic(self):
        """Неизвестная мнемоника."""
        with self.assertRaises(AssemblerError):
            parse_source("- jump: 1")

    def test_operand_out_of_range(self):
        """Операнд не помещается в поле B."""
        with self.assertRaises(AssemblerError):
            parse_source("- write_mem: 16384")
        with self.assertRaises(AssemblerError):
            parse_source("- load_const: 131072")

    def test_negative_operand(self):
        """Отрицательный операнд."""
        with self.assertRaises(AssemblerError):
            parse_source("- load_const: -1")

    def test_not_integer(self):
        """Операнд не целое число."""
        with self.assertRaises(AssemblerError):
            parse_source("- load_const: abc")

    def test_not_list(self):
        """Корень документа не список."""
        with self.assertRaises(AssemblerError):
            parse_source("load_const: 1")

    def test_bad_command_shape(self):
        """Элемент списка — не пара «мнемоника: операнд»."""
        with self.assertRaises(AssemblerError):
            parse_source("- [load_const, 1]")


if __name__ == "__main__":
    unittest.main()

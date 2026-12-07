"""Тесты интерпретатора: загрузка константы, чтение и запись памяти."""

import unittest

from tests.helpers import run_example
from uvm.encoder import encode_program
from uvm.errors import MachineError
from uvm.isa import LOAD_CONST, READ_MEM, WRITE_MEM, Instruction
from uvm.machine import Machine

CODE_END = 300


def build(*commands):
    """Собирает машину из списка пар (код операции, операнд)."""
    program = [Instruction(a=a, b=b) for a, b in commands]
    return Machine(encode_program(program))


class CommandsTest(unittest.TestCase):
    """Поведение отдельных команд."""

    def test_load_const(self):
        """Загрузка константы кладёт значение на стек."""
        machine = build((LOAD_CONST, 701))
        machine.run()
        self.assertEqual(machine.stack, [701])

    def test_write_then_read(self):
        """Запись по адресу «снятый элемент + смещение» и чтение."""
        machine = build(
            (LOAD_CONST, CODE_END),
            (LOAD_CONST, 42),
            (WRITE_MEM, 5),
            (READ_MEM, CODE_END + 5),
        )
        machine.run()
        self.assertEqual(machine.memory[CODE_END + 5], 42)
        self.assertEqual(machine.stack, [42])

    def test_stack_underflow(self):
        """Запись при пустом стеке — ошибка."""
        with self.assertRaises(MachineError):
            build((WRITE_MEM, 0)).run()

    def test_address_out_of_memory(self):
        """Выход адреса за пределы памяти — ошибка."""
        machine = build(
            (LOAD_CONST, 131071),
            (LOAD_CONST, 1),
            (WRITE_MEM, 16383),
        )
        with self.assertRaises(MachineError):
            machine.run()

    def test_bad_program_size(self):
        """Размер программы должен быть кратен 3."""
        with self.assertRaises(MachineError):
            Machine(bytes([0xD9, 0x2B]))


class CopyArrayTest(unittest.TestCase):
    """Тестовая программа: копирование массива."""

    def test_copy_array(self):
        """Массив из 5 элементов скопирован с адреса 1000 на 2000."""
        expected = [11, 22, 33, 44, 55]
        source = run_example("copy_array.yaml", 1000, 1005)
        target = run_example("copy_array.yaml", 2000, 2005)
        self.assertEqual(list(source.values()), expected)
        self.assertEqual(list(target.values()), expected)


if __name__ == "__main__":
    unittest.main()

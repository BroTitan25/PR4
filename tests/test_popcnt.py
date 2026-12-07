"""Тесты АЛУ: команда popcnt."""

import unittest

from tests.helpers import run_example
from uvm.encoder import encode_program
from uvm.errors import MachineError
from uvm.isa import LOAD_CONST, POPCNT, Instruction
from uvm.machine import Machine

DATA_ADDRESS = 500


def popcount(value):
    """Эталонный подсчёт единичных бит."""
    return bin(value).count("1")


class PopcntCommandTest(unittest.TestCase):
    """Поведение команды popcnt."""

    def test_result_goes_to_memory(self):
        """Результат записан по адресу «снятый элемент + смещение»."""
        program = [
            Instruction(a=LOAD_CONST, b=DATA_ADDRESS),
            Instruction(a=LOAD_CONST, b=0b1011),
            Instruction(a=POPCNT, b=3),
        ]
        machine = Machine(encode_program(program))
        machine.run()
        self.assertEqual(machine.memory[DATA_ADDRESS + 3], 3)
        self.assertEqual(machine.stack, [])

    def test_stack_underflow(self):
        """popcnt при пустом стеке — ошибка."""
        machine = Machine(encode_program([Instruction(a=POPCNT, b=0)]))
        with self.assertRaises(MachineError):
            machine.run()


class PopcntDemoTest(unittest.TestCase):
    """Тестовая программа с вычислениями popcnt."""

    def test_demo_program(self):
        """Результаты в памяти совпадают с эталонными значениями."""
        values = [0, 1, 255, 1023, 85, 65535, 131071]
        source = run_example("popcnt_demo.yaml", 1000, 1007)
        result = run_example("popcnt_demo.yaml", 2000, 2007)
        self.assertEqual(list(source.values()), values)
        self.assertEqual(
            list(result.values()), [popcount(item) for item in values]
        )
        self.assertEqual(list(result.values()), [0, 1, 8, 10, 4, 16, 17])


if __name__ == "__main__":
    unittest.main()

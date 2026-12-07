"""Тестовая задача: поэлементный popcnt над вектором длины 8."""

import unittest

from tests.helpers import run_example

VECTOR_START = 1000
RESULT_START = 2000
VECTOR_LENGTH = 8

CASES = {
    "vector_popcnt_1.yaml": [0, 1, 2, 3, 4, 5, 6, 7],
    "vector_popcnt_2.yaml": [
        255, 256, 1023, 4096, 65535, 12345, 99999, 131071,
    ],
    "vector_popcnt_3.yaml": [170, 85, 15, 240, 1000, 65536, 77777, 5],
}


def popcount(value):
    """Эталонный подсчёт единичных бит."""
    return bin(value).count("1")


class VectorPopcntTest(unittest.TestCase):
    """Дамп памяти соответствует требованиям задачи."""

    def check_case(self, name, vector):
        """Проверяет исходный и результирующий векторы в дампе."""
        end_vector = VECTOR_START + VECTOR_LENGTH
        end_result = RESULT_START + VECTOR_LENGTH
        source = run_example(name, VECTOR_START, end_vector)
        result = run_example(name, RESULT_START, end_result)
        self.assertEqual(list(source.values()), vector)
        self.assertEqual(
            list(result.values()), [popcount(item) for item in vector]
        )

    def test_three_programs(self):
        """Три программы с разными данными."""
        for name, vector in CASES.items():
            with self.subTest(program=name):
                self.check_case(name, vector)


if __name__ == "__main__":
    unittest.main()

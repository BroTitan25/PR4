"""Вспомогательные функции для тестов."""

import csv
import os
import tempfile

from uvm.assembler import main as assembler_main
from uvm.interpreter import main as interpreter_main

EXAMPLES = os.path.join(os.path.dirname(__file__), "..", "examples")


def example_path(name):
    """Возвращает путь к файлу из каталога examples."""
    return os.path.join(EXAMPLES, name)


def run_example(name, start, end):
    """Ассемблирует и выполняет пример, возвращает дамп {адрес: значение}."""
    with tempfile.TemporaryDirectory() as folder:
        binary = os.path.join(folder, "program.bin")
        dump = os.path.join(folder, "dump.csv")
        assert assembler_main([example_path(name), binary]) == 0
        assert interpreter_main([binary, dump, "--range", str(start),
                                 str(end)]) == 0
        with open(dump, encoding="utf-8", newline="") as source:
            rows = list(csv.DictReader(source))
    return {int(row["address"]): int(row["value"]) for row in rows}

"""Модель УВМ: объединённая память, стек и цикл интерпретации."""

import csv

from uvm.encoder import decode
from uvm.errors import MachineError
from uvm.isa import (
    COMMAND_SIZE,
    BYTE_MASK,
    LOAD_CONST,
    POPCNT,
    READ_MEM,
    WRITE_MEM,
)

MEMORY_SIZE = 1 << 17
MIN_ADDRESS = 0


class Machine:
    """УВМ: общая память команд и данных, стек операндов."""

    def __init__(self, code, memory_size=MEMORY_SIZE):
        """Загружает машинный код с адреса 0 объединённой памяти."""
        if len(code) % COMMAND_SIZE:
            raise MachineError("размер программы не кратен размеру команды")
        if len(code) > memory_size:
            raise MachineError("программа не помещается в память")
        self.memory = [MIN_ADDRESS] * memory_size
        self.memory[:len(code)] = list(code)
        self.code_size = len(code)
        self.stack = []
        self.pc = MIN_ADDRESS
        self.handlers = {
            LOAD_CONST: self.load_const,
            READ_MEM: self.read_mem,
            WRITE_MEM: self.write_mem,
            POPCNT: self.popcnt,
        }

    def run(self):
        """Выполняет программу от начала до конца кода."""
        while self.pc < self.code_size:
            self.step()

    def step(self):
        """Читает, декодирует и выполняет одну команду."""
        cells = self.memory[self.pc:self.pc + COMMAND_SIZE]
        instruction = decode(bytes(cell & BYTE_MASK for cell in cells))
        self.pc += COMMAND_SIZE
        self.handlers[instruction.a](instruction.b)

    def push(self, value):
        """Кладёт значение на вершину стека."""
        self.stack.append(value)

    def pop(self):
        """Снимает значение с вершины стека."""
        if not self.stack:
            raise MachineError("стек пуст")
        return self.stack.pop()

    def check_address(self, address):
        """Проверяет, что адрес лежит в пределах памяти."""
        if address < MIN_ADDRESS or address >= len(self.memory):
            raise MachineError(f"адрес {address} вне памяти")

    def load(self, address):
        """Читает ячейку памяти."""
        self.check_address(address)
        return self.memory[address]

    def store(self, address, value):
        """Записывает значение в ячейку памяти."""
        self.check_address(address)
        self.memory[address] = value

    def load_const(self, operand):
        """Загрузка константы: новый элемент стека — поле B."""
        self.push(operand)

    def read_mem(self, operand):
        """Чтение: новый элемент стека — значение по адресу B."""
        self.push(self.load(operand))

    def write_mem(self, operand):
        """Запись: значение — вершина стека, адрес — следующий + B."""
        value = self.pop()
        address = self.pop()
        self.store(address + operand, value)

    def popcnt(self, operand):
        """popcnt: число единичных бит значения — в память по адресу.

        Значение — вершина стека, адрес — следующий элемент + B.
        """
        value = self.pop()
        address = self.pop()
        self.store(address + operand, bin(value).count("1"))

    def dump_csv(self, path, start, end):
        """Сохраняет память [start, end) в CSV: address,value."""
        if not MIN_ADDRESS <= start <= end <= len(self.memory):
            raise MachineError(f"неверный диапазон адресов {start}..{end}")
        with open(path, "w", encoding="utf-8", newline="") as target:
            writer = csv.writer(target, lineterminator="\n")
            writer.writerow(["address", "value"])
            for address in range(start, end):
                writer.writerow([address, self.memory[address]])

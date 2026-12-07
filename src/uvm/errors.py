"""Исключения проекта."""


class UvmError(Exception):
    """Базовая ошибка УВМ."""


class AssemblerError(UvmError):
    """Ошибка разбора или трансляции программы на языке ассемблера."""


class MachineError(UvmError):
    """Ошибка выполнения программы интерпретатором."""

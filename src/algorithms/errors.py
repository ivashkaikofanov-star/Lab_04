"""Свои классы исключений для пакета algorithms."""


class AlgorithmError(Exception):
    """Базовое исключение для всех ошибок пакета algorithms."""


class QueueEmptyError(AlgorithmError):
    """Очередь пуста: нельзя извлечь или посмотреть элемент."""


class InvalidExponentError(AlgorithmError):
    """Недопустимый показатель степени."""


class InvalidTypeError(AlgorithmError):
    """Недопустимый тип элементов для операции."""
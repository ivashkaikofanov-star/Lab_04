"""Сортировки: вставками и быстрая."""

import random

from algorithms.errors import InvalidTypeError


def validate_items(items):
    """Проверяет, что элементы сравнимы между собой.

    Args:
        items: Список элементов для проверки.

    Raises:
        InvalidTypeError: Если элементы не сравнимы между собой.
    """
    if len(items) < 2:
        return
    first = items[0]
    is_num = isinstance(first, (int, float)) and not isinstance(first, bool)
    for item in items[1:]:
        if is_num:
            if not isinstance(item, (int, float)) or isinstance(item, bool):
                raise InvalidTypeError(
                    "Нельзя сравнивать числа с другими типами"
                )
        else:
            if type(item) is not type(first):
                raise InvalidTypeError(
                    "Элементы списка должны быть одного типа"
                )


def insertion_sort(items):
    """Сортирует список вставками.

    Сложность: O(n^2) по времени, O(n) по памяти.

    Args:
        items: Итерируемый объект с сортируемыми элементами.

    Returns:
        Новый отсортированный список.

    Raises:
        InvalidTypeError: Если элементы не сравнимы между собой.
    """
    result = list(items)
    validate_items(result)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def quick_sort(items, seed=None):
    """Сортирует список быстрой сортировкой.

    Сложность: O(n log n) в среднем, O(n^2) в худшем.

    Args:
        items: Итерируемый объект с сортируемыми элементами.
        seed: Начальное значение генератора (int, str, bytes
            или None). Одинаковый seed — одинаковый выбор pivot.

    Returns:
        Новый отсортированный список.

    Raises:
        InvalidTypeError: Если элементы не сравнимы между собой.
    """
    result = list(items)
    validate_items(result)
    rng = random.Random(seed)
    quick_sort_inplace(result, 0, len(result) - 1, rng)
    return result


def quick_sort_inplace(arr, low, high, rng):
    """Сортирует часть списка arr[low:high+1] на месте.

    Args:
        arr: Список для сортировки.
        low: Нижняя граница (включительно).
        high: Верхняя граница (включительно).
        rng: Генератор случайных чисел для выбора pivot.
    """
    while low < high:
        pivot_index = rng.randint(low, high)
        arr[low], arr[pivot_index] = arr[pivot_index], arr[low]
        pivot = arr[low]
        i = low
        for j in range(low + 1, high + 1):
            if arr[j] < pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[low], arr[i] = arr[i], arr[low]
        if i - low < high - i:
            quick_sort_inplace(arr, low, i - 1, rng)
            low = i + 1
        else:
            quick_sort_inplace(arr, i + 1, high, rng)
            high = i - 1
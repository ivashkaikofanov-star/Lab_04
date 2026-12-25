"""Генераторы тестовых наборов чисел."""

import random


def gen_random(n, seed=None):
    """Создаёт список случайных чисел.

    Args:
        n: Размер списка.
        seed: Начальное значение генератора (int, str, bytes
            или None).

    Returns:
        Список из n случайных чисел от -100000 до 100000.
    """
    rng = random.Random(seed)
    return [rng.randint(-100000, 100000) for _ in range(n)]


def gen_sorted(n, seed=None):
    """Создаёт отсортированный по возрастанию список.

    Args:
        n: Размер списка.
        seed: Начальное значение генератора (int, str, bytes
            или None).

    Returns:
        Отсортированный список из n чисел.
    """
    return sorted(gen_random(n, seed))


def gen_reversed(n, seed=None):
    """Создаёт список, отсортированный по убыванию.

    Args:
        n: Размер списка.
        seed: Начальное значение генератора (int, str, bytes
            или None).

    Returns:
        Список из n чисел по убыванию.
    """
    return sorted(gen_random(n, seed), reverse=True)


def gen_nearly_sorted(n, seed=None):
    """Создаёт почти отсортированный список.

    Args:
        n: Размер списка.
        seed: Начальное значение генератора (int, str, bytes
            или None).

    Returns:
        Почти отсортированный список из n чисел.
    """
    result = gen_sorted(n, seed)
    if n < 2:
        return result
    rng = random.Random(seed)
    swaps = max(1, n // 20)
    for _ in range(swaps):
        i = rng.randrange(n)
        j = rng.randrange(n)
        result[i], result[j] = (result[j], result[i])
    return result


def gen_many_duplicates(n, seed=None):
    """Создаёт список с большим количеством дубликатов.

    Args:
        n: Размер списка.
        seed: Начальное значение генератора (int, str, bytes
            или None).

    Returns:
        Список из n чисел в диапазоне от 0 до 9.
    """
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]
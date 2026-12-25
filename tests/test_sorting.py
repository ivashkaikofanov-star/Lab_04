"""Тесты для algorithms.sorting."""

import random

import pytest

from algorithms.errors import InvalidTypeError
from algorithms.sorting import insertion_sort, quick_sort


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_empty(func):
    """Пустой список — возвращается пустой список."""
    assert func([]) == []


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_single(func):
    """Один элемент — возвращается он же."""
    assert func([67]) == [67]
    assert func([-1337]) == [-1337]
    assert func([0]) == [0]


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_sorted(func):
    """Уже отсортированный список остаётся отсортированным."""
    data = [1, 2, 3, 5, 10, 42, 67, 100, 256, 999, 1337]
    assert func(data) == data


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_reversed(func):
    """Обратный список сортируется по возрастанию."""
    data = [1337, 999, 256, 100, 67, 42, 10, 5, 3, 2, 1]
    expected = [1, 2, 3, 5, 10, 42, 67, 100, 256, 999, 1337]
    assert func(data) == expected


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_duplicates(func):
    """Дубликаты сохраняются в нужном количестве."""
    data = [7, 7, 3, 3, 3, 42, 42, 0, 0, 7, 13, 13]
    expected = [0, 0, 3, 3, 3, 7, 7, 7, 13, 13, 42, 42]
    assert func(data) == expected


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_negative(func):
    """Отрицательные числа сортируются корректно."""
    data = [-7, 42, -1337, 0, 17, -42, 256, -1]
    expected = [-1337, -42, -7, -1, 0, 17, 42, 256]
    assert func(data) == expected


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
@pytest.mark.parametrize("size", [0, 1, 2, 5, 10, 50, 100, 200, 500])
def test_sort_matches_sorted(func, size):
    """Сортировка совпадает с sorted() на случайных массивах."""
    rng = random.Random(1337 + size)
    data = [rng.randint(-1000, 1000) for _ in range(size)]
    assert func(data) == sorted(data)


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_no_mutate(func):
    """Входной список не изменяется."""
    data = [67, 42, 1337, 0, -7, 256, 17, 999]
    copy_before = data.copy()
    func(data)
    assert data == copy_before


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_invalid_mixed(func):
    """Смесь чисел и строк — InvalidTypeError."""
    with pytest.raises(InvalidTypeError):
        func([1, "два", 3])


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_invalid_bool(func):
    """bool среди чисел — InvalidTypeError."""
    with pytest.raises(InvalidTypeError):
        func([1, True, 3])


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_int_float(func):
    """int и float вместе — допустимо (оба числа)."""
    data = [3, 1.5, 2, 0.5, 42, -7.7]
    assert func(data) == sorted(data)


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_strings(func):
    """Строки одного типа — допустимо, сортируются лексикографически."""
    data = ["banana", "apple", "cherry", "date"]
    assert func(data) == sorted(data)


@pytest.mark.parametrize("func", [insertion_sort, quick_sort])
def test_sort_large(func):
    """Большой массив (1000 элементов) сортируется корректно."""
    rng = random.Random(2026)
    data = [rng.randint(-10000, 10000) for _ in range(1000)]
    assert func(data) == sorted(data)


def test_quick_sorted():
    """Quick sort не деградирует на уже отсортированном массиве."""
    data = list(range(1000))
    assert quick_sort(data) == data


def test_quick_reversed():
    """Quick sort не деградирует на обратном массиве."""
    data = list(range(1000, 0, -1))
    assert quick_sort(data) == list(range(1, 1001))
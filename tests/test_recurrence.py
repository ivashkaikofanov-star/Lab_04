"""Тесты для algorithms.recurrence."""

import pytest

from algorithms.errors import InvalidExponentError
from algorithms.recurrence import pow_iterative, pow_recursive


@pytest.mark.parametrize(
    "number, degree, expected",
    [
        (2, 10, 1024),
        (3, 4, 81),
        (5, 0, 1),
        (7, 1, 7),
        (13, 2, 169),
        (17, 3, 4913),
        (42, 2, 1764),
        (67, 0, 1),
        (100, 2, 10000),
        (256, 8, 18446744073709551616),
        (1337, 3, 2389597353),
        (-7, 3, -343),
        (-7, 2, 49),
        (0, 5, 0),
        (0, 0, 1),
    ],
)
def test_pow_iterative(number, degree, expected):
    """Степени: итеративная версия."""
    assert pow_iterative(number, degree) == expected


@pytest.mark.parametrize(
    "number, degree, expected",
    [
        (2, 10, 1024),
        (3, 4, 81),
        (5, 0, 1),
        (7, 1, 7),
        (13, 2, 169),
        (17, 3, 4913),
        (42, 2, 1764),
        (67, 0, 1),
        (100, 2, 10000),
        (256, 8, 18446744073709551616),
        (1337, 3, 2389597353),
        (-7, 3, -343),
        (-7, 2, 49),
        (0, 5, 0),
        (0, 0, 1),
    ],
)
def test_pow_recursive(number, degree, expected):
    """Степени: рекурсивная версия."""
    assert pow_recursive(number, degree) == expected


@pytest.mark.parametrize(
    "number, degree, expected",
    [
        (2, -3, 0.125),
        (5, -2, 0.04),
        (10, -1, 0.1),
        (3, -4, 1 / 81),
        (-2, -3, -0.125),
        (-2, -2, 0.25),
        (7, -5, 1 / 16807),
        (42, -1, 1 / 42),
        (1337, -2, 1 / 1787569),
        (0.5, 3, 0.125),
        (2.5, 2, 6.25),
    ],
)
def test_pow_iterative_negative(number, degree, expected):
    """Отрицательные степени: итеративная версия."""
    assert pow_iterative(number, degree) == pytest.approx(expected)


@pytest.mark.parametrize(
    "number, degree, expected",
    [
        (2, -3, 0.125),
        (5, -2, 0.04),
        (10, -1, 0.1),
        (3, -4, 1 / 81),
        (-2, -3, -0.125),
        (-2, -2, 0.25),
        (7, -5, 1 / 16807),
        (42, -1, 1 / 42),
        (1337, -2, 1 / 1787569),
        (0.5, 3, 0.125),
        (2.5, 2, 6.25),
    ],
)
def test_pow_recursive_negative(number, degree, expected):
    """Отрицательные степени: рекурсивная версия."""
    assert pow_recursive(number, degree) == pytest.approx(expected)


@pytest.mark.parametrize(
    "bad_degree",
    [2.5, 3.14159, "степень", "abc", True, False, None, [1], (1, 2)],
)
def test_pow_iterative_invalid_degree(bad_degree):
    """Недопустимый degree: итеративная версия."""
    with pytest.raises(InvalidExponentError):
        pow_iterative(2, bad_degree)


@pytest.mark.parametrize(
    "bad_degree",
    [2.5, 3.14159, "степень", "abc", True, False, None, [1], (1, 2)],
)
def test_pow_recursive_invalid_degree(bad_degree):
    """Недопустимый degree: рекурсивная версия."""
    with pytest.raises(InvalidExponentError):
        pow_recursive(2, bad_degree)


def test_pow_iterative_zero_negative():
    """0 в отрицательной степени - ошибка."""
    with pytest.raises(InvalidExponentError):
        pow_iterative(0, -1)


def test_pow_recursive_zero_negative():
    """0 в отрицательной степени - ошибка."""
    with pytest.raises(InvalidExponentError):
        pow_recursive(0, -1)


def test_pow_iterative_zero_negative_numb():
    """0 в степени -7 - это ошибка."""
    with pytest.raises(InvalidExponentError):
        pow_iterative(0, -7)


def test_pow_recursive_zero_negative_numb():
    """0 в степени -7 - это ошибка."""
    with pytest.raises(InvalidExponentError):
        pow_recursive(0, -7)


@pytest.mark.parametrize(
    "number, degree",
    [
        (2, 1000),
        (3, 500),
        (5, 300),
        (10, 100),
        (7, 73),
        (13, 50),
        (-2, 101),
        (-3, 100),
        (42, 17),
        (67, 12),
    ],
)
def test_pow_equal_large(number, degree):
    """Итеративная и рекурсивная версии дают одно и то же."""
    assert pow_iterative(number, degree) == pow_recursive(number, degree)


@pytest.mark.parametrize(
    "number, degree",
    [
        (2, -100),
        (3, -50),
        (5, -20),
        (10, -10),
        (7, -7),
        (13, -5),
        (-2, -11),
        (-3, -10),
        (42, -3),
        (67, -2),
    ],
)
def test_pow_equal_negative(number, degree):
    """Отрицательные степени: обе версии возвращают одно и то же."""
    assert pow_iterative(number, degree) == pytest.approx(
        pow_recursive(number, degree)
    )


def test_pow_recursive_deep():
    """Рекурсия глубиной ~log2(degree) не падает на больших degree."""
    result = pow_recursive(2, 1000)
    assert result == 2 ** 1000


def ttest_pow_iterative_int():
    """Для неотрицательных степеней результат - int."""
    assert isinstance(pow_iterative(2, 10), int)
    assert isinstance(pow_recursive(2, 10), int)


def test_pow_iterative_float():
    """Для отрицательных степеней результат - float."""
    assert isinstance(pow_iterative(2, -3), float)
    assert isinstance(pow_recursive(2, -3), float)
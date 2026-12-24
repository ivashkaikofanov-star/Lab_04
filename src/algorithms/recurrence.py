"""Быстрое возведение в степень."""

from algorithms.errors import InvalidExponentError


def pow_iterative(number, degree):
    """Возводит число в степень итеративно.

    Сложность: O(log |degree|) по времени, O(1) по памяти.

    Args:
        number: Основание степени.
        degree: Показатель степени (целое число).

    Returns:
        Результат возведения number в степень degree.

    Raises:
        InvalidExponentError: Если degree не целое, bool
            или 0 в отрицательной степени.
    """
    if not isinstance(degree, int) or isinstance(degree, bool):
        raise InvalidExponentError(
            "Показатель степени должен быть целым числом"
        )
    if number == 0 and degree < 0:
        raise InvalidExponentError(
            "Ноль нельзя возвести в отрицательную степень"
        )
    negative = degree < 0
    degree = abs(degree)
    result = 1
    current = number
    while degree > 0:
        if degree % 2 == 1:
            result *= current
        current *= current
        degree //= 2
    if negative:
        return 1 / result
    return result


def pow_recursive(number, degree):
    """Возводит число в степень рекурсивно.

    Сложность: O(log |degree|) по времени, O(log |degree|) стека.

    Args:
        number: Основание степени.
        degree: Показатель степени (целое число).

    Returns:
        Результат возведения number в степень degree.

    Raises:
        InvalidExponentError: Если degree не целое, bool
            или 0 в отрицательной степени.
    """
    if not isinstance(degree, int) or isinstance(degree, bool):
        raise InvalidExponentError(
            "Показатель степени должен быть целым числом"
        )
    if number == 0 and degree < 0:
        raise InvalidExponentError(
            "Ноль нельзя возвести в отрицательную степень"
        )
    if degree < 0:
        positive = pow_recursive(number, -degree)
        return 1 / positive
    if degree == 0:
        return 1
    half = pow_recursive(number, degree // 2)
    if degree % 2 == 0:
        return half * half
    return half * half * number
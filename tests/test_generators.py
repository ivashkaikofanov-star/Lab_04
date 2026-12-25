"""Тесты для algorithms.generators."""

import pytest

from algorithms.generators import (
    gen_many_duplicates,
    gen_nearly_sorted,
    gen_random,
    gen_reversed,
    gen_sorted,
)

GENERATORS = [
    gen_random,
    gen_sorted,
    gen_reversed,
    gen_nearly_sorted,
    gen_many_duplicates,
]


@pytest.mark.parametrize("func", GENERATORS)
@pytest.mark.parametrize("n", [0, 1, 2, 10, 100])
def test_size(func, n):
    """Длина списка - n."""
    assert len(func(n, seed=42)) == n


@pytest.mark.parametrize("func", GENERATORS)
def test_seed_reproducible(func):
    """Одинаковый seed даёт одинаковый результат."""
    assert func(67, seed=1017) == func(67, seed=1017)


@pytest.mark.parametrize("func", [gen_random, gen_many_duplicates])
def test_different_seeds_differ(func):
    """Разные seed почти всегда дают разные результаты."""
    assert func(1000, seed=1) != func(1000, seed=2)


def test_gen_sorted_is_sorted():
    """gen_sorted отсортирован."""
    data = gen_sorted(102, seed=42)
    assert data == sorted(data)


def test_gen_reversed_is_reversed():
    """gen_reversed отсортирован по убыванию."""
    data = gen_reversed(102, seed=42)
    assert data == sorted(data, reverse=True)


def test_gen_nearly_sorted_almost():
    """gen_nearly_sorted почти отсортирован."""
    data = gen_nearly_sorted(100, seed=42)
    sorted_data = sorted(data)
    diffs = sum(1 for a, b in zip(data, sorted_data) if a != b)
    assert diffs < len(data)
    assert data != sorted_data


def test_gen_many_duplicates_has_duplicates():
    """в gen_many_duplicates есть дубликаты."""
    data = gen_many_duplicates(100, seed=42)
    assert len(set(data)) < len(data)


def test_empty_all():
    """n = 0 даёт пустой список для генераторов."""
    for func in GENERATORS:
        assert func(0, seed=42) == []


def test_single_all():
    """n = 1 даёт список из одного элемента."""
    for func in GENERATORS:
        assert len(func(1, seed=42)) == 1
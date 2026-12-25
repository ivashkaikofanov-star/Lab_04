"""Тесты для algorithms.queue."""

import pytest

from algorithms.errors import QueueEmptyError
from algorithms.queue import Queue


def test_enqueue_dequeue():
    """Добавили - извлекли то же самое."""
    q = Queue()
    q.enqueue(67)
    assert q.dequeue() == 67


def test_fifo_order():
    """FIFO: первый пришёл - первый ушёл."""
    q = Queue()
    q.enqueue("apple")
    q.enqueue("banana")
    q.enqueue("cherry")
    assert q.dequeue() == "apple"
    assert q.dequeue() == "banana"
    assert q.dequeue() == "cherry"


def test_peek_does_not_remove():
    """peek возвращает первый, не удаляя его."""
    q = Queue()
    q.enqueue(1337)
    q.enqueue(42)
    assert q.peek() == 1337
    assert len(q) == 2
    assert q.dequeue() == 1337


def test_len():
    """len растёт при enqueue и падает при dequeue."""
    q = Queue()
    assert len(q) == 0
    q.enqueue(0)
    assert len(q) == 1
    q.enqueue(-7)
    assert len(q) == 2
    q.enqueue(3.14)
    assert len(q) == 3
    q.dequeue()
    assert len(q) == 2
    q.dequeue()
    assert len(q) == 1
    q.dequeue()
    assert len(q) == 0


def test_bool():
    """Пустая очередь - False, а непустая будет True."""
    q = Queue()
    assert not q
    q.enqueue(None)
    assert q
    q.dequeue()
    assert not q


def test_dequeue_empty():
    """dequeue на пустой очереди выдаёт QueueEmptyError."""
    q = Queue()
    with pytest.raises(QueueEmptyError):
        q.dequeue()


def test_peek_empty():
    """peek на пустой очереди выдаёт QueueEmptyError."""
    q = Queue()
    with pytest.raises(QueueEmptyError):
        q.peek()


def test_invariant_after_enqueue():
    """После добавления в пустую очередь элемента первый - это добавленный."""
    q = Queue()
    q.enqueue(67)
    assert q.peek() == 67
    assert len(q) == 1
    assert bool(q) is True


def test_single_element():
    """Очередь из одного элемента."""
    q = Queue()
    q.enqueue((1, 2))
    assert q.peek() == (1, 2)
    assert q.dequeue() == (1, 2)
    assert not q


def test_many_elements():
    """Много элементов, извлекаем все по порядку."""
    q = Queue()
    items = [67, 1337, 42, 0, -7, 256, 17, 999, 13, 31]
    for item in items:
        q.enqueue(item)
    for item in items:
        assert q.dequeue() == item
    assert len(q) == 0
    assert not q
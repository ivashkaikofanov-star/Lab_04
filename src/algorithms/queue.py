"""Очередь (FIFO)."""

from collections import deque

from algorithms.errors import QueueEmptyError


class Queue:
    """Очередь: первый пришёл — первый ушёл (FIFO)."""

    def __init__(self):
        """Создаёт пустую очередь."""
        self._items = deque()

    def enqueue(self, item):
        """Добавляет элемент в конец очереди.

        Args:
            item: Элемент для добавления.
        """
        self._items.append(item)

    def dequeue(self):
        """Извлекает и возвращает первый элемент очереди.

        Returns:
            Первый элемент очереди.

        Raises:
            QueueEmptyError: Если очередь пуста.
        """
        if not self._items:
            raise QueueEmptyError("Очередь пуста")
        return self._items.popleft()

    def peek(self):
        """Возвращает первый элемент, не удаляя его.

        Returns:
            Первый элемент очереди.

        Raises:
            QueueEmptyError: Если очередь пуста.
        """
        if not self._items:
            raise QueueEmptyError("Очередь пуста")
        return self._items[0]

    def __len__(self):
        """Возвращает количество элементов в очереди."""
        return len(self._items)

    def __bool__(self):
        """Возвращает True, если очередь не пуста."""
        return bool(self._items)
# lab_04

Алгоритмический мини-пакет: быстрая степень, сортировки, очередь, генераторы тестовых наборов и benchmark.

## Что умеет

**Рекуррентная задача (быстрая степень):**
- итеративная версия `pow_iterative(number, degree)`
- рекурсивная версия `pow_recursive(number, degree)`
- поддержка отрицательных степеней
- проверка недопустимого ввода (`InvalidExponentError`)

**Сортировки:**
- `insertion_sort(items)` — квадратичная, O(n²)
- `quick_sort(items, seed=None)` — эффективная, O(n log n) в среднем
- входной список не изменяется, возвращается новый
- пустой список, дубликаты, отрицательные числа поддерживаются
- неверный тип элементов даёт `InvalidTypeError`

**Структура данных:**
- `Queue` (очередь, FIFO)
- операции: `enqueue`, `dequeue`, `peek`, `len`, `bool`
- операция над пустой очередью даёт `QueueEmptyError`

**Генераторы наборов:**
- `gen_random(n, seed=None)` — случайный
- `gen_sorted(n, seed=None)` — отсортированный
- `gen_reversed(n, seed=None)` — обратный
- `gen_nearly_sorted(n, seed=None)` — почти отсортированный
- `gen_many_duplicates(n, seed=None)` — с большим количеством дубликатов
- поддержка `seed` для воспроизводимости

**Benchmark:**
- сравнение `insertion_sort` и `quick_sort`
- размеры 100, 1000, 10000
- 5 повторов на каждый запуск
- генерация входа не входит в измеряемое время
- для каждого повтора независимая копия входа
- вывод Markdown-таблицы и CSV

## Установка

    pip install -e .

Если нужны тесты и линтер:

    pip install -e ".[test,lint]"

## Как пользоваться

Импорт из пакета:

    from algorithms.recurrence import pow_iterative, pow_recursive
    from algorithms.sorting import insertion_sort, quick_sort
    from algorithms.queue import Queue
    from algorithms.generators import gen_random, gen_sorted

Пример:

    from algorithms.sorting import quick_sort
    result = quick_sort([3, 1, 2])
    print(result)  # [1, 2, 3]

Запуск benchmark:

    python benchmarks/run_benchmark.py

## Ошибки

Все исключения лежат в `algorithms/errors.py`.

- `AlgorithmError` — базовое исключение
- `QueueEmptyError` — очередь пуста
- `InvalidExponentError` — недопустимый показатель степени
- `InvalidTypeError` — недопустимый тип элементов

Пример:

    from algorithms.queue import Queue
    q = Queue()
    q.dequeue()  # QueueEmptyError

## Структура

    src/algorithms/
      __init__.py
      errors.py         — свои классы исключений
      recurrence.py     — быстрая степень (итеративно и рекурсивно)
      sorting.py        — insertion sort и quick sort
      queue.py          — очередь (FIFO)
      generators.py     — генераторы тестовых наборов
    tests/
      test_recurrence.py
      test_sorting.py
      test_queue.py
      test_generators.py
    benchmarks/
      run_benchmark.py
    pyproject.toml
    README.md

## Тесты

    python -m pytest

## Проверка стиля

    ruff check .

## Анализ сложности

**Быстрая степень:**
- время: O(log |degree|)
- память: O(1) итеративно, O(log |degree|) рекурсивно (стек вызовов)

**Insertion sort:**
- время: O(n²) в среднем и худшем случае, O(n) в лучшем (уже отсортированный)
- память: O(n) (копия входа)

**Quick sort:**
- время: O(n log n) в среднем, O(n²) в худшем (при неудачном выборе pivot)
- память: O(log n) в среднем (стек рекурсии), O(n) в худшем
- случайный выбор pivot снижает вероятность худшего случая

**Queue:**
- enqueue: O(1)
- dequeue: O(1)
- peek: O(1)
- len: O(1)
- bool: O(1)
- память: O(n)

## Ограничение рекурсии Python

`pow_recursive` использует рекурсию глубиной O(log |degree|). При степени 1000 глубина около 10, при степени 10^9 около 30. Лимит рекурсии Python по умолчанию 1000 (`sys.getrecursionlimit()`), так что запас огромный. `quick_sort` тоже рекурсивный, глубина O(log n) в среднем, O(n) в худшем. На размере 10000 глубина около 14 в среднем.

## Benchmark

Запуск:

    python benchmarks/run_benchmark.py

Результат печатается в консоль как Markdown-таблица и сохраняется в `benchmark_results.csv`.

Ожидаемая картина:
- `insertion_sort` на 10000 элементов занимает заметно больше времени, чем на 1000 (квадратичный рост)
- `quick_sort` на 10000 элементов занимает ненамного больше, чем на 1000 (логарифмический рост)
- на уже отсортированном и обратном входе `insertion_sort` ведёт себя по-разному: на отсортированном быстрее, на обратном медленнее
- `quick_sort` с случайным pivot не деградирует на отсортированном и обратном входе
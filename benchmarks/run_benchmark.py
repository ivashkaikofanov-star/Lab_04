"""Benchmark сортировок на разных наборах данных."""

import csv
import time

from algorithms.generators import (
    gen_many_duplicates,
    gen_nearly_sorted,
    gen_random,
    gen_reversed,
    gen_sorted,
)
from algorithms.sorting import insertion_sort, quick_sort

SIZES = [100, 1000, 10000]
REPEATS = 5
SEED = 1981
GENERATORS = {
    "random": gen_random,
    "sorted": gen_sorted,
    "reversed": gen_reversed,
    "nearly_sorted": gen_nearly_sorted,
    "many_duplicates": gen_many_duplicates,
}
SORTS = {
    "insertion_sort": insertion_sort,
    "quick_sort": quick_sort,
}


def measure(sort_func, data):
    """Замер времени сортировки одной копии списка."""
    copy = data.copy()
    start = time.perf_counter()
    sort_func(copy)
    end = time.perf_counter()
    return end - start


def run():
    """Запуск benchmark и печать Markdown-таблицы."""
    rows = []
    for size in SIZES:
        for gen_name, gen_func in GENERATORS.items():
            base = gen_func(size, seed=SEED)
            for sort_name, sort_func in SORTS.items():
                times = []
                for _ in range(REPEATS):
                    times.append(measure(sort_func, base))
                avg = sum(times) / len(times)
                rows.append((size, gen_name, sort_name, avg))
    print_table(rows)
    save_csv(rows)


def print_table(rows):
    """Печать Markdown-таблицы."""
    print("| size | generator | sort | avg time, s |")
    print("|---:|---|---|---:|")
    for size, gen, sort, avg in rows:
        print(f"| {size} | {gen} | {sort} | {avg:.6f} |")


def save_csv(rows):
    """Сохранение результатов в CSV."""
    with open("benchmark_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["size", "generator", "sort", "avg_time_s"])
        for size, gen, sort, avg in rows:
            writer.writerow([size, gen, sort, f"{avg:.6f}"])


if __name__ == "__main__":
    run()